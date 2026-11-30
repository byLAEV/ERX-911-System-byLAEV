# Security Evidence Storage

Store sanitized, synthetic and non-sensitive test artifacts under one directory per case:

`security/evidence/<CASE-ID>/`

Each evidence directory must contain:
- Original reproduction inputs and outputs.
- Environment and command record.
- `SHA256SUMS` generated from the exact files in the package.
- A short README describing the artifacts and any redactions.

Example hash command (run from the evidence directory):

```bash
sha256sum -- * > SHA256SUMS
sha256sum --check SHA256SUMS
```

Do not include SHA256SUMS in its own input set; regenerate it after artifact changes. Prefer a deterministic archive or an explicitly enumerated manifest for nested directories. Never rewrite original evidence after a finding is recorded; add a new version/addendum and link it.

Do not store real caller data, audio, transcripts, precise live locations, personal identifiers, credentials, private keys, API tokens or institutional secrets in the repository. Keep restricted originals in an approved private evidence store and publish a digest plus a safe redacted record where appropriate.

A digest demonstrates byte-level consistency relative to the recorded digest. It does not prove the artifact's truth, origin, completeness or trusted timestamp.
