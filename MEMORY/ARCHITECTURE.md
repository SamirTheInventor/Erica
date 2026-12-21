# ERICA MEMORY — Persistent Context Architecture

## Purpose

Provide reliable continuity across conversations, sessions, compatible models, and authorized devices. Memory is more than a transcript archive: it must support retrieval, correction, provenance, timelines, and project state.

## Memory layers

- **Conversation archive:** Original conversations with timestamps and session/source metadata.
- **Profile:** User-confirmed stable preferences and relevant background.
- **Timeline:** Important events and changes over time.
- **Preferences:** Communication, workflow, accessibility, and interaction preferences.
- **Projects:** Goals, requirements, decisions, artifacts, milestones, blockers, and next actions.
- **Knowledge notes:** Useful facts with source, confidence, date, and expiry/review guidance.
- **Corrections:** Superseded assumptions and user-confirmed corrections.
- **Memory index:** Searchable map of records and their relationships.

## Memory record metadata

Each memory record should track:
- Unique identifier.
- Content and category.
- Created and last-confirmed timestamps.
- Source (user statement, imported record, measured data, or model inference).
- Confidence and evidence.
- Sensitivity classification.
- Retention/expiry policy.
- Related project or timeline references.
- Whether the user has confirmed, corrected, or disputed it.

## Learning and updates

Do not treat every statement as permanent truth. Distinguish durable facts from temporary circumstances, speculation, jokes, hypotheticals, and quoted material. Resolve conflicts by preserving history and marking old values as superseded rather than silently rewriting the past.

The user must be able to inspect, correct, export, and delete memory. Sensitive information should not be retained merely because it appeared in a conversation.

## Retrieval

Retrieve only context relevant to the current request. Rank by relevance, recency, confidence, and user confirmation. Cite or identify source records internally so ERICA can explain where an important remembered detail came from.

## Conversation archive

Archive storage must be encrypted when private. Store timestamps, conversation identifiers, project associations, and integrity metadata. Avoid placing secrets in logs. Define retention and deletion behavior before enabling automatic archival.

## Cross-model continuity

Models access memory only through a controlled API or retrieval layer. Do not rely on pasting an entire archive into prompts. The memory service owns persistence; the model receives only the context necessary for the current task.
