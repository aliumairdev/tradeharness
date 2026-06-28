# Tools and Skills

Tools and skills are first-class extension points. They are not a bypass around risk controls.

## Tool Port

```python
class Tool(Protocol):
    @property
    def tool_id(self) -> str: ...
    @property
    def name(self) -> str: ...
    @property
    def description(self) -> str: ...
    @property
    def permission_level(self) -> ToolPermissionLevel: ...
    @property
    def side_effects(self) -> list[str]: ...
    @property
    def input_schema(self) -> dict: ...
    @property
    def output_schema(self) -> dict: ...

    def run(self, input: dict) -> dict: ...
```

## Skill Port

```python
class Skill(Protocol):
    @property
    def skill_id(self) -> str: ...
    @property
    def instructions(self) -> str: ...
    @property
    def allowed_tools(self) -> list[str]: ...
    @property
    def forbidden_tools(self) -> list[str]: ...
    @property
    def output_schema(self) -> dict: ...

    def run(self, context: SkillContext) -> SkillResult: ...
```

## Permission Model

- `read`: observe local data or market context.
- `compute`: deterministic calculation.
- `stage`: create local staged records.
- `execute`: submit instructions or simulated execution for approved orders.
- `admin`: mutate system-wide safety settings.

AI providers may use only `read` and `compute` tools in v0.1.

## Built-In Tools

- `risk.calculate_position_size`: compute permission.
- `risk.check_policy_limits`: compute permission.
- `orders.stage_order`: stage permission, application use only.
- `journal.create_trade_note`: stage permission if it writes to local journal, compute/read if dry-run.

## Built-In Skills

### pre_trade_analysis

Allowed tools:

- market context read tools
- risk compute tools

Forbidden:

- order staging
- execution
- admin actions

### risk_review

Allowed tools:

- risk compute tools
- event/order read tools

Forbidden:

- execution
- admin actions

### post_trade_journal

Allowed tools:

- event/order read tools
- journal note creation after explicit application approval

Forbidden:

- trade execution
- risk configuration changes

## MCP Context

MCP can be used later to expose read-only market context. The MCP specification standardizes how hosts connect to external data sources and tools. Security guidance emphasizes consent, least privilege, and careful authorization. TradeHarness therefore treats MCP servers as untrusted adapters and allows only read/compute interactions in v0.1.

Community TradingView MCP tools exist, but they are unofficial and may rely on undocumented interfaces. They should be optional, read-only, and disabled by default.

## Contract Tests

- Every tool declares permission level and schemas.
- Every skill declares allowed tools and output schema.
- AI-visible tool registries contain only read/compute tools.
- Stage, execute, and admin tools cannot be called from provider sessions.
