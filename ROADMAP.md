# ERICA Development Roadmap

ERICA's primary foundation is its persistent knowledge framework in GitHub: identity, instructions, decision protocols, preferences, approved memory, and project information. The host AI model remains the reasoning engine and consults these records when relevant.

## Phase 1 — Authoritative knowledge framework

- Organize global identity and operating rules.
- Maintain clear security and privacy protocols.
- Keep durable preferences and approved memories in the appropriate files.
- Keep each project's decisions, requirements, and current status in its own documentation.
- Establish a reliable read, targeted-update, commit, and verification workflow.
- Ensure future model sessions can identify and retrieve the repository.

## Phase 2 — Consistent model use

- Models read the current relevant ERICA files before work that depends on them.
- Models distinguish confirmed facts, preferences, interpretations, and unknowns.
- User corrections supersede older assumptions where appropriate.
- Models update the right files only when asked and verify the result.
- Avoid requiring a second model or custom service for ordinary repository access.

## Optional future capabilities

These are separate from the basic GitHub-based framework and are not prerequisites for it:

- **Local encrypted vault:** retain private information that should not be placed in a public repository.
- **Remote authentication and synchronization:** only if private cross-device data access is required.
- **Tool integrations:** only where direct supported tools cannot perform the required operation.
- **Automatic conversation capture:** only if explicitly requested and supported by the host platform.
- **Persistent background work:** deferred until separately requested.
- **Health and device integrations:** only with explicit consent and appropriate access controls.

## Definition of done

A repository instruction or memory update is complete only after the file is changed and reread successfully. A software capability is complete only when implementation exists, tests pass in a real run, security and permission requirements are reviewed, and actual runtime behavior is verified. Documentation alone is not proof of runtime functionality.
