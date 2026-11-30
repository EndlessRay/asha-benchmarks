# Audit verification

Asha writes every answer to a ledger row carrying a SHA-512 hash of the
response; answers with a structured claim record are also committed to an
append-only Merkle tree. A public endpoint serves a SHA-512 commitment over the
vector counts of 20 named collections, which you can recompute with no DNAi
code. This document shows how any third party can check the commitment without
trusting DNAi beyond the bytes the public API returns.

## 1. Corpus-state commitment (live, reproducible now)

A public endpoint returns a SHA-512 hash over the per-collection vector counts:

```
GET https://api.askasha.org/api/audit/corpus-state/public
```

`verify_audit.py` (this directory, Python standard library only, no DNAi code)
fetches that endpoint and **recomputes the hash from the returned manifest**:

```
$ python3 verify_audit.py corpus
== Corpus-state commitment verification ==
  collections counted : 20
  total vectors       : 110,979,163
  published corpus_hash:  d1f70cb8a6778d1d8f515f3b765f996c3949bcd3422513d83628d0663dd524def653e618283edfa3a3e943c3bb8fb8b5b5b4e26a21bcdc8c764df34d5a40a41d
  recomputed corpus_hash: d1f70cb8a6778d1d8f515f3b765f996c3949bcd3422513d83628d0663dd524def653e618283edfa3a3e943c3bb8fb8b5b5b4e26a21bcdc8c764df34d5a40a41d
  RESULT: VALID (commitment binds to the published counts)
```

What this proves: the published hash is a deterministic SHA-512 of the exact
collection counts the endpoint reports. Changing any count changes the hash, so
anyone can check the published counts against the commitment. The preimage is
`"|".join(f"{name}:{count}")` over collections sorted by name; the verifier
reimplements that independently, so the check does not rely on DNAi code.

**Scope of the public commitment.** The endpoint commits to the publicly
disclosable knowledge collections (the 20 largest, ~111M vectors: the bulk of
the corpus by vector count, including `pkg2_abstracts`, `openalex_top_cited`,
`wikidata_medical`, and other large clinical and research sources). The full
knowledge corpus spans more collections (many smaller domain sets); per-user
memory and per-tenant collections are excluded by design, because enumerating
them publicly would leak the existence of individual users. The commitment
covers the large, shareable sources so the hash is meaningful and reproducible
without exposing private data.

## 2. Merkle tree for structured claim records

Answers with a structured claim record are also committed to an append-only
Merkle tree. `receipt.json` is a representative example made by
`figures/make_audit_figure.py` and does not come from a user's answer. The
verifier recomputes the root from the example leaf and its path:

```
$ python3 verify_audit.py inclusion --receipt receipt.json
  inclusion: VALID
  signature: VALID (root is signed by the published key)
```

At each step it computes `SHA-512(0x01 || left || right)`, the standard
construction, and checks the Ed25519 signature against the receipt's public key.
The signing key in the example is a representative key. Production root signing
with a published audit key, and a public endpoint that serves receipts for live
answers, do not exist yet.

## What is required to check this

- **Corpus commitment:** nothing beyond the public endpoint and `verify_audit.py`.
  Anyone can run it today.
- **Example receipt:** the file and `verify_audit.py`. It shows the Merkle path
  computation on a representative record; it says nothing about any user's
  answer.
