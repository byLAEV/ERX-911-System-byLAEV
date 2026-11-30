# Adversarial Lab — Quick Guide

This directory contains synthetic, non-production attack reproductions.

Run:

```bash
python -m unittest tests.test_adversarial_lab -v
```

Interpretation is deliberately inverted from ordinary acceptance tests:
ADV-01 and ADV-02 passing means the documented weakness was reproduced.
They are not security passes. Read
`docs/security/ERX-ADVERSARIAL-LAB-001.md` before interpreting results.

No public telephone network, live emergency service, real caller data or
institutional credentials are used.
