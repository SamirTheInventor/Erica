# ERICA MEMORY — Persistent Context Architecture

## Purpose

Maintain an organized, durable collection of user-approved context that compatible AI models can retrieve and use across conversations. Memory includes more than conversation transcripts: it includes confirmed preferences, useful background, important changes, corrections, and project state.

## Primary repository-based memory

For the current ERICA foundation, GitHub files are the versioned source of truth for information intended to guide future model conversations.

- **Identity and global rules:** `CORE/IDENTITY.md`.
- **Security and privacy rules:** `CORE/SECURITY.md`.
- **General preferences and approved user context:** designated profile or memory documents.
- **Project memory:** the relevant project's own documentation.
- **Corrections:** update the authoritative record while preserving important history when useful.
- **Roadmap and implementation status:** `ROADMAP.md` and relevant project documents.

A model should retrieve the current relevant files when the user asks to continue work or when a response depends on ERICA context. It should not assume that repository content has been loaded if it has not actually retrieved it.

When the user asks to remember, save, or correct information, update the appropriate file through available GitHub access, then reread it to verify the change. If write access is unavailable, disclose that the information has not been saved.

## Memory layers

- **Profile:** User-confirmed durable preferences and relevant background.
- **Preferences:** Communication, workflow, accessibility, and interaction preferences.
- **Timeline:** Important events and changes over time.
- **Projects:** Goals, requirements, decisions, artifacts, milestones, blockers, and next actions.
- **Knowledge notes:** Useful facts with source, confidence, date, and review guidance.
- **Corrections:** Superseded assumptions and user-confirmed corrections.
- **Conversation archive:** Optional transcript history; not required for the basic repository-based memory framework.

## Memory quality

Do not treat every statement as permanent truth. Distinguish durable facts from temporary circumstances, speculation, jokes, hypotheticals, and quoted material. Record whether information is user-confirmed or inferred. Resolve conflicts by giving priority to the latest confirmed user correction.

Retrieve only context relevant to the current request. Keep global preferences separate from project-specific decisions.

## Privacy and retention

Never place passwords, API keys, access tokens, recovery codes, or other secrets in GitHub. Public repository files must not contain sensitive private records. Store sensitive information only in an appropriately access-controlled system, with explicit user authorization and suitable retention controls.

The user should be able to inspect, correct, export, and delete stored information. Do not retain sensitive information merely because it appeared in a conversation.

## Optional private storage

An encrypted local vault or remote memory service may be added for private records that do not belong in a public repository. Such storage is a separate capability and is not a prerequisite for reading or updating ERICA's public framework files.
