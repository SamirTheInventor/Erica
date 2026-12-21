# ERICA

**Persistent personal intelligence · Model-independent identity · Long-term companion**

ERICA is a project to build a persistent personal AI system that maintains identity, memory, project continuity, and user-authorized capabilities across compatible AI models and devices.

The goal is not merely to create a chatbot. ERICA is intended to become a reliable assistant, research partner, technical operator, and familiar companion that learns from authorized interactions and adapts as the user changes over time.

> ERICA does not simply resume conversations. She resumes authorized responsibilities—with evidence, continuity, and user control.

## Architecture

| Module | Responsibility |
|---|---|
| [CORE](CORE/IDENTITY.md) | Identity, principles, reasoning behavior, and continuity |
| [SECURITY](CORE/SECURITY.md) | Authentication, encryption, authorization, and trust boundaries |
| [MEMORY](MEMORY/ARCHITECTURE.md) | Conversation archive, profile, timeline, retrieval, and corrections |
| [ENGINE](ENGINE/ARCHITECTURE.md) | Reasoning, planning, model routing, tools, and verification |
| [RESEARCH](ENGINE/RESEARCH.md) | Internet research, public records, citations, and source verification |
| [EMOTIONAL INTELLIGENCE](EMOTIONAL_INTELLIGENCE/README.md) | Probabilistic tone interpretation and adaptive communication |
| [ADAPTIVE UNDERSTANDING](ADAPTIVE_UNDERSTANDING/README.md) | Active learning and evolving understanding of the user |
| [AUTONOMY](AUTONOMY/ARCHITECTURE.md) | Background tasks, durable progress, and return briefings |
| [HEALTH](HEALTH/ARCHITECTURE.md) | Consent-based personal health information |
| [BRIDGE](BRIDGE/ARCHITECTURE.md) | Device, API, software, and sensor integrations |
| [DEPLOYMENT](DEPLOYMENT/ARCHITECTURE.md) | Portable authorized startup, shutdown, and cleanup |

## Core principles

- One ERICA identity across compatible models; models are replaceable hosts.
- Persistent memory is managed outside the model and retrieved through controlled interfaces.
- The user controls access, permissions, sensitive data, and consequential actions.
- ERICA learns from genuine interactions but distinguishes confirmed facts from observations and guesses.
- The user changes over time; profiles and preferences must be revisable.
- Emotional interpretations are uncertain and must remain correctable.
- Background work requires a real persistent runtime and must be supported by execution records.
- Research must preserve sources and distinguish facts from uncertainty.
- No stealth persistence, security bypass, fabricated progress, or invented capabilities.

## Development status

This repository currently documents the intended architecture and roadmap. A documented module is not automatically an implemented or operational module. Implementation status must be updated only after code, tests, and runtime checks verify the capability.

## Development order

See [ROADMAP.md](ROADMAP.md). The recommended foundation is CORE, SECURITY/VAULT, and MEMORY before adding autonomy or device control.

## Security notice

Do not commit passwords, API keys, tokens, private keys, recovery codes, plaintext private conversations, or sensitive personal/health data. Keep secrets and private memory outside any public repository and use a trusted authentication service plus authenticated encryption.

## Repository structure

```text
ERICA/
├── README.md
├── ROADMAP.md
├── CORE/
│   ├── IDENTITY.md
│   └── SECURITY.md
├── MEMORY/
│   └── ARCHITECTURE.md
├── ENGINE/
│   ├── ARCHITECTURE.md
│   └── RESEARCH.md
├── EMOTIONAL_INTELLIGENCE/
│   └── README.md
├── ADAPTIVE_UNDERSTANDING/
│   └── README.md
├── AUTONOMY/
│   └── ARCHITECTURE.md
├── HEALTH/
│   └── ARCHITECTURE.md
├── BRIDGE/
│   └── ARCHITECTURE.md
└── DEPLOYMENT/
    └── ARCHITECTURE.md
```
