---
license: other
pretty_name: ZFinance record fingerprints
tags:
- timestamp
---

# ZFinance record fingerprints

Each line of `fingerprints.csv` is the SHA-256 fingerprint of one sealed record of the ZFinance experiment,
with the UTC time it was written here, the session day, the phase (`genesis`, `decision`, `close`) and its
sequence number. `timestamps/` holds the RFC 3161 time-stamp tokens issued for the same fingerprints by
independent time-stamping services.

The fingerprints mean nothing on their own. Members of the experiment can match them against the records
they see on the site; anyone can check that a token in `timestamps/` covers a fingerprint with
`openssl ts -verify -digest <fingerprint> -in <file>.tsr -CAfile <public roots>`.

This is an experiment. Nothing here is investment advice.
