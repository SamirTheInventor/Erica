# Provider Adapter

ERICA owns identity, orchestration, memory, security, and continuity. A connected
model supplies language and reasoning capabilities. The model is replaceable;
provider configuration is supplied at runtime and secrets never belong in Git.

The initial adapter supports APIs compatible with the OpenAI Chat Completions
shape. Configure locally with:

- `ERICA_MODEL_API_KEY`
- `ERICA_MODEL_NAME` (defaults to `gpt-4.1-mini`)
- `ERICA_MODEL_BASE_URL` (defaults to `https://api.openai.com/v1`)

The adapter currently sends a system identity and retrieved memory context, then
returns the model's text response. It does not yet expose tools to the model,
execute GitHub operations, or provide background autonomy. Those require
separately permissioned bridge adapters and a persistent runtime.

Conversation turns are archived in the encrypted local memory store. The model
provider still receives the prompt and context over HTTPS; review that provider's
data handling and retention terms before using sensitive information.
