# Provider Contracts

Decision providers propose decisions. They do not execute trades.

## DecisionProvider Port

```python
class DecisionProvider(Protocol):
    @property
    def provider_id(self) -> str: ...

    def decide(self, context: DecisionContext) -> DecisionResult: ...
```

## Required Behavior

- Accept a validated `DecisionContext`.
- Return exactly one `DecisionResult`.
- Use strict schemas for all external outputs.
- Include rationale and confidence.
- Never call an executor.
- Never mutate order status.
- Never approve or reject orders.
- Never disable or edit risk rules.
- Never receive execute/admin tools.

## Built-In Providers

### manual

Prompts the local user or accepts CLI-provided fields and returns a strict `DecisionResult`.

### simulated

Returns deterministic decisions for tests and examples.

### codex

Optional v0.1 stub or guarded subprocess adapter. It may use Codex CLI non-interactive mode only after explicit config enables it. OpenAI docs describe `codex exec` as the non-interactive script/CI mode. This adapter must validate structured output and must not allow Codex to run trading actions.

### claude

Optional v0.1 stub or guarded subprocess adapter. Anthropic docs describe Claude Code as a terminal CLI and document MCP integration. This adapter must restrict tools, validate output, and treat Claude output as a proposal only.

### openai-api

Future API adapter. OpenAI Structured Outputs should be used with strict JSON schema so responses conform to the expected decision shape.

### anthropic-api

Future API adapter. If MCP connector features are used, allowed tools must be read/compute only.

## Output Validation

Provider outputs are untrusted until:

1. parsed as JSON
2. validated by strict Pydantic schema
3. mapped into domain-safe value objects
4. stored as a decision
5. passed through deterministic risk checks

## Provider Contract Tests

Every provider must prove:

- `provider_id` is stable.
- `decide()` returns a `DecisionResult`.
- invalid provider output is rejected.
- no provider receives execute/admin tools.
- providers cannot execute or stage orders directly.
