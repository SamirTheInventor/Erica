# ERICA Development Roadmap

ERICA's primary foundation is its persistent knowledge framework in GitHub: identity, instructions, decision protocols, preferences, approved memory, and project information. The host AI model remains the reasoning engine and consults these records when relevant.

## Phase 1 — Shared knowledge foundation

- [x] Organize global identity and operating rules.
- [x] Maintain clear security, privacy, and permission protocols.
- [x] Keep durable preferences and approved memories in the appropriate files.
- [x] Keep each project's decisions, requirements, and current status in its own documentation.
- [x] Establish repository read, targeted-update, commit, and verification procedures.
- [x] Establish a canonical, model-readable operating guide.

## Phase 2 — Consistent model startup and use

- [x] Define one canonical activation sequence in START-HERE.md.
- [x] Require a separate user reply after the activation question.
- [x] Distinguish the public start signal from real authentication and authorization.
- [x] Define successful activation as confirmed retrieval and usable context—not software installation or background execution.
- [x] Define continuous use, instruction precedence, and task interpretation.
- [x] Define targeted memory updates, conflict handling, and read-back verification.
- [ ] Test activation behavior across compatible AI models and chat environments.
- [ ] Validate the guide against the current repository after future structural changes.

## Optional future capabilities

These are separate from the basic GitHub-based framework and are not prerequisites for it:

- **Secure cross-device authentication:** only if actual identity verification or access to private resources is required; must use a trusted verifier and non-public credential storage.
- **Local encrypted vault:** retain private information that should not be placed in the public repository.
- **Tool integrations:** only where direct supported tools cannot perform the required operation.
- **Automatic conversation capture:** only if explicitly requested and supported by the host platform.
- **Persistent background work:** deferred until separately requested.
- **Health and device integrations:** only with explicit consent and appropriate access controls.

## Definition of done

A repository instruction or memory update is complete only after the file is changed and reread successfully. A software capability is complete only when implementation exists, tests pass in a real run, security and permission requirements are reviewed, and actual runtime behavior is verified. Documentation alone is not proof of runtime functionality.
