# ERICA MEMORY — Shared Cross-Device Context

## Purpose

Maintain an organized, durable collection of user-approved context that compatible AI models can retrieve and use across separate devices and conversations. Memory includes confirmed preferences, useful background, important changes, corrections, and project state—not just transcripts.

## GitHub as shared memory

For this ERICA design, the public GitHub repository is the shared persistence layer and source of truth. It is intentionally public so any authorized-by-the-user device/session can retrieve the same memory and continue with consistent context. Because the repository is public, its contents are also readable by anyone else.

The repository is not merely a pointer to a separate memory system. The approved records stored in its files are the persistent cross-device memory itself.

## Memory layers and locations

- **Identity and global rules:** `CORE/IDENTITY.md`.
- **Security and permission rules:** `CORE/SECURITY.md`.
- **Profile:** user-confirmed durable background and stable context.
- **Preferences:** communication, workflow, accessibility, and interaction preferences.
- **Timeline:** important events and changes over time.
- **Projects:** goals, requirements, decisions, artifacts, milestones, blockers, and next actions in project-specific files.
- **Knowledge notes:** useful facts with source, confidence, date, and review guidance.
- **Corrections:** latest confirmed user corrections are authoritative; preserve useful history when appropriate.
- **Conversation archive:** optional transcript history; only conversations or decisions actually written to the repository are persistent there.

General profile, preferences, timeline, and knowledge notes should be organized in appropriate files under `MEMORY/`. Keep project-specific details in their project files rather than mixing them into global identity.

## Read and update

A model should retrieve the current relevant files from GitHub when the user asks to continue work or when a response depends on ERICA context. Do not assume that repository content has been loaded if it has not actually been retrieved.

When the user asks to remember, save, or correct information:
1. Identify the correct memory category and file.
2. Read its latest version.
3. Make a targeted update without erasing unrelated context.
4. Preserve the distinction between user-confirmed facts and uncertain interpretations.
5. Commit the change.
6. Reread the file and verify the resulting revision before confirming the save.

If write access is unavailable, disclose that the information has not been saved.

## Memory quality

Do not treat every statement as permanent truth. Distinguish durable facts from temporary circumstances, speculation, jokes, hypotheticals, and quoted material. Record source and confirmation status where useful. Resolve conflicts by giving priority to the latest confirmed user correction.

Retrieve only context relevant to the current request, while ensuring that the shared profile and global preferences are consulted when they materially affect the response.

## Public visibility and security

The repository is public by design for cross-device handoff. The user chooses what personal continuity information is included in this shared record. Anyone may read it, copy it, or retain copies of prior commits.

Never place passwords, API keys, access tokens, recovery codes, or other authentication secrets in GitHub. Before adding especially sensitive personal information, confirm the user intends it to be public. Do not mistake public repository access for private-vault authentication or permission to access external accounts/devices.

## Optional private storage

An encrypted local vault or remote memory service may be added for information the user does not want included in the public shared record. This is optional and is not a prerequisite for the basic GitHub-based cross-device memory framework.
