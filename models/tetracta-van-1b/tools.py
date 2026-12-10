"""
Tetracta VAN-1B — tool runtime.

The model was instruction-tuned to emit `<|tool_call|>{"name": ..., "arguments": {...}}`.
This module ACTUALLY EXECUTES those calls and feeds the result back as `<|tool_result|>`,
then lets the model continue to a final answer.

Tools: calculate (safe AST arithmetic, no eval) · web_search (DuckDuckGo) ·
       unit_convert · get_time

    python tools.py                          # built-in test set
    python tools.py --ask "How many feet is 250 meters?"

MEASURED LIMITATION (see model card): the model emits a correct tool call ~4/6 of the
time, but frequently CORRUPTS DIGITS when copying a tool result into its answer
(tool returns 2726784 -> model writes 2762784). In production, render tool results
programmatically instead of trusting the model to repeat them.
"""
import argparse
import ast
import datetime
import json
import operator
import os
import re

from modeling_van import (AST, END, TOOL_RESULT, build_prompt, generate, load,
                          load_tokenizer)

HERE = os.path.dirname(os.path.abspath(__file__))

# ── tools ────────────────────────────────────────────────────────────────────
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg,
        ast.Mod: operator.mod, ast.FloorDiv: operator.floordiv}


def _eval_node(node):
    """Safe arithmetic: no eval(); numbers and the four operations only."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp):
        return _OPS[type(node.op)](_eval_node(node.left), _eval_node(node.right))
    if isinstance(node, ast.UnaryOp):
        return _OPS[type(node.op)](_eval_node(node.operand))
    raise ValueError("expression not allowed")


def calculate(arguments):
    expr = str(arguments.get("expression", arguments.get("expr", ""))).replace("^", "**")
    try:
        r = _eval_node(ast.parse(expr, mode="eval").body)
        return {"result": round(r, 6) if isinstance(r, float) else r}
    except Exception as e:
        return {"error": f"invalid expression: {e}"}


def web_search(arguments):
    q = str(arguments.get("query", arguments.get("q", "")))
    try:
        from ddgs import DDGS
        with DDGS() as d:
            hits = list(d.text(q, max_results=3))
        if not hits:
            return {"error": "no results"}
        return {"results": [{"title": h.get("title", "")[:120],
                             "snippet": h.get("body", "")[:300]} for h in hits]}
    except Exception as e:
        return {"error": f"search failed: {type(e).__name__}: {str(e)[:80]}"}


_FACTORS = {("m", "ft"): 3.28084, ("ft", "m"): 0.3048, ("km", "mi"): 0.621371,
            ("mi", "km"): 1.60934, ("kg", "lb"): 2.20462, ("lb", "kg"): 0.453592}
_ALIAS = {"me": "m", "fe": "ft", "ki": "km", "mi": "mi", "po": "lb"}


def unit_convert(arguments):
    try:
        v = float(str(arguments.get("value", 0)).replace(",", ""))
        a = str(arguments.get("from", "")).lower()[:2].strip()
        b = str(arguments.get("to", "")).lower()[:2].strip()
        a, b = _ALIAS.get(a, a), _ALIAS.get(b, b)
        if (a, b) == ("c", "f"):
            return {"result": round(v * 9 / 5 + 32, 2), "unit": "F"}
        if (a, b) == ("f", "c"):
            return {"result": round((v - 32) * 5 / 9, 2), "unit": "C"}
        f = _FACTORS.get((a, b))
        if f is None:
            return {"error": f"unsupported conversion {a}->{b}"}
        return {"result": round(v * f, 4), "unit": b}
    except Exception as e:
        return {"error": str(e)[:80]}


def get_time(arguments):
    return {"result": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "note": "server local time"}


TOOLS = {"calculate": calculate, "web_search": web_search, "unit_convert": unit_convert,
         "get_time": get_time, "search": web_search, "convert": unit_convert}

_JSON = re.compile(r"\{.*\}", re.S)


# ── agent loop ───────────────────────────────────────────────────────────────
def run(model, sp, question,
        system="You are an assistant that can use tools.", max_steps=3, verbose=True):
    ids = build_prompt(sp, question, system)
    trace = []
    for _ in range(max_steps):
        text = generate(model, sp, ids, max_new_tokens=140, temperature=0.3)
        blob = _JSON.search(text)
        if not blob or '"name"' not in text:
            trace.append({"type": "answer", "text": text})
            return text, trace
        try:
            call = json.loads(blob.group(0))
            name = call.get("name") or call.get("tool") or ""
            args = call.get("arguments") or call.get("input") or call.get("args") or {}
        except Exception:
            trace.append({"type": "malformed_call", "text": text[:200]})
            return text, trace
        fn = TOOLS.get(name)
        result = fn(args) if fn else {"error": f"unknown tool: {name}"}
        trace.append({"type": "call", "tool": name, "arguments": args, "result": result})
        if verbose:
            print(f"   [tool] {name}({json.dumps(args)}) -> {json.dumps(result)[:160]}", flush=True)
        ids += sp.encode(text) + [END, TOOL_RESULT] + sp.encode(json.dumps(result)) + [END, AST]
    text = generate(model, sp, ids, max_new_tokens=140, temperature=0.3)
    trace.append({"type": "answer", "text": text})
    return text, trace


if __name__ == "__main__":
    import torch
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", default=None)
    ap.add_argument("--ask", default=None)
    ap.add_argument("--device", default=None)
    a = ap.parse_args()
    device = a.device or ("cuda" if torch.cuda.is_available() else "cpu")

    sp = load_tokenizer()
    model = load(a.ckpt, device)

    questions = [a.ask] if a.ask else [
        "What is 3456 times 789?",
        "How many feet is 250 meters?",
        "What is 1250 divided by 25, then plus 7?",
        "Search the web for the capital of Portugal.",
        "What is the current time?",
        "Convert 90 kg to pounds.",
    ]
    report, ok = [], 0
    for q in questions:
        print(f"\n> {q}")
        answer, trace = run(model, sp, q)
        print(f"= {answer[:300]}")
        report.append({"question": q, "answer": answer, "trace": trace})
        if any(t["type"] == "call" and "error" not in t["result"] for t in trace):
            ok += 1
    json.dump(report, open(os.path.join(HERE, "tools_report.json"), "w"),
              ensure_ascii=False, indent=1)
    print(f"\nsuccessful tool calls: {ok}/{len(questions)} -> tools_report.json")
