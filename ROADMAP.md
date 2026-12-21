# ERICA Development Roadmap

ERICA is the bridge and coordinating intelligence layer. AI models provide replaceable reasoning and language capabilities; ERICA manages identity, memory, model selection, tools, permissions, continuity, and task state.

## Phase 1 — Local identity, security, and memory
Implemented initial version: authenticated local vault, encrypted SQLite memory, and CLI. Further security hardening and recovery design remain.

## Phase 2 — Model connection and conversation continuity
Initial implementation: OpenAI-compatible text adapter, ERICA orchestration, memory context injection, and encrypted local conversation archive. Remaining: provider testing, multi-turn session quality, model routing, and resilient error handling.

## Phase 3 — Bridge and tool orchestration
Build permissioned adapters for GitHub, files, browser/search, and supported integrations. Require explicit authorization for consequential actions. Record tool calls and verified outcomes.

## Phase 4 — Adaptive understanding and emotional intelligence
Learn communication preferences and user-approved context from interactions. Keep observations probabilistic, correctable, and under user control. Do not make sensitive inferences automatically.

## Phase 5 — Persistent autonomy
Build a durable task queue, scheduler, background worker, checkpoints, retry limits, artifact tracking, and truthful return briefings. Requires an always-on local or cloud runtime and explicitly configured credentials.

## Phase 6 — Research
Integrate approved search and public-record sources with source provenance and citations.

## Phase 7 — Health and device integrations
Add only supported integrations after explicit consent, least-privilege permissions, encrypted storage, audit, and revocation controls.

## Phase 8 — Deployment and cross-device continuity
Build authorized installers, device adapters, secure synchronization, session management, and cleanup.

## Definition of done

A phase is complete only when implementation exists, tests pass in a real run, security and permission requirements are reviewed, and documentation reflects verified behavior. A design document or successful commit is not proof of runtime functionality.
