# ERICA Development Roadmap

ERICA's primary foundation is its persistent knowledge framework in GitHub: identity, instructions, decision protocols, preferences, approved memory, and project information. The host AI model remains the reasoning engine and consults these records when relevant.

## Phase 1 — Shared knowledge foundation

- Organize global identity and operating rules.
- Maintain clear security, privacy, and permission protocols.
- Keep durable preferences and approved memories in the appropriate files.
- Keep each project's decisions, requirements, and current status in its own documentation.
- Establish reliable repository read, targeted-update, commit, and verification workflows.
- Make the cross-device handoff instructions clear and consistent.

## Phase 2 — Consistent model startup and use

- A new model session retrieves the current repository using the supplied link or supported GitHub access.
- The model reads the required bootstrap files and relevant project/memory records.
- After successful retrieval, it confirms the repository connection and then displays the requested password prompt.
- The prompt is not secure authentication. No model may claim that a password was verified without a real trusted verifier.
- Models distinguish confirmed facts, preferences, interpretations, and unknowns.
- User corrections supersede older assumptions where appropriate.
- Models update the correct files only when asked and verify each write.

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
