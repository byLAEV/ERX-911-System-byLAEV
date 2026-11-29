# ERX-911 Executable Laboratory — LAB-001

## Purpose
A reproducible, synthetic-data-only environment for the current ERX UTXO prototype. It exercises the three-phase call lifecycle, one-time consumption, concurrency, and OTS outbox semantics.

This laboratory does not connect to telephone networks, public-safety answering points, CAD systems, real operators, or live emergency services.

## Run
From the repository root with Python 3.10 or newer:

    python -m simulation.run_lab
    python -m unittest discover -s tests -v

No third-party Python dependency is required for this first pass; the engine uses SQLite.

## What it tests
- Synthetic ingress creates phase-1 UTXO.
- Simulated destination acceptance consumes it.
- Simulated operator protocol creates phase-2 UTXO.
- Synthetic location and dialogue references append to the event log without extra UTXOs or OTS commitments.
- Closure consumes phase-2 and creates phase-3 UTXO.
- Exactly three OTS outbox commitments are inspected.
- Two independent SQLite connections race to consume one outpoint; exactly one must win.

## Important boundaries
The OTS records remain PENDING. This lab does not submit, upgrade, or verify OpenTimestamps proofs and does not claim Bitcoin anchoring. Institutional booleans in the existing prototype are simulated fixtures, not credentials or real institutional integrations. Institutional interfaces remain mandatory for any pilot. Extended audit tooling remains outside the commercial core.

A passing local lab does not prove distributed multi-host safety, institutional interoperability, legal compliance, high availability, or production readiness.
