# Specification: hello-world-agent

> **Guidelines**: Read all applicable guidelines before executing ANY tasks below:
> - [guidelines.md](../guidelines.md) — Universal execution rules
> - [guidelines-agent.md](../guidelines-agent.md) — Universal agent patterns
> - [guidelines-agent-python.md](../guidelines-agent-python.md) — Python implementation details
> - [guidelines-agent-skills.md](../guidelines-agent-skills.md) — Runtime skills patterns
> - [guidelines-agent-mcp.md](../guidelines-agent-mcp.md) — MCP integration patterns

---

## Basic Setup

- [x] Read the project input (`product-requirements-document.md` and `intent.md` at the solution root)
- [x] Bootstrap agent code in `assets/hello-world-agent/` using instructions from the sap-agent-bootstrap section. (invoke from inside `assets/hello-world-agent/`, use copy commands — do NOT create files manually)
- [x] Install dependencies, validate the agent starts and responds at `/.well-known/agent.json`

---

## Runtime Skills

> This agent has a single deterministic response — no multi-step workflows, no domain-specific rules, no reference material. **No runtime skills needed.**

---

## Project-Specific Tasks

## Hello World Response Behaviour

- [x] Open `assets/hello-world-agent/app/agent.py`
- [x] Locate the system prompt function (`@prompt_section` / `get_system_prompt`) and set the agent's instruction to: **"You are a simple Hello World agent. Respond to every message with exactly: Hello World"**
- [x] Locate the agent's response handler (the `stream` method in `SampleAgent`) and verify it passes the system prompt to the LLM correctly
- [x] Confirm that any test message sent to the agent returns a response containing "Hello World"

## Agent Metadata

- [x] Open `assets/hello-world-agent/app/agent.py` and set the agent name to `"Hello World Agent"` and description to `"A minimal demo agent that responds Hello World to every message"`
- [x] Verify `/.well-known/agent.json` reflects the correct name and description after startup

---

## Business Instrumentation

- [x] Add instrumentation for each PRD milestone using `instrumentation.log_milestone` and a named OpenTelemetry span around its business operation. The template already provides a generic startup log and request/tool spans — do not duplicate them.
  - **M1 — Agent Scaffold Created**: Emit on agent startup — Achieved: `M1.achieved: agent scaffold created — project structure and entry point ready`
  - **M2 — Hello World Logic Implemented**: Emit after the response handler processes a message — Achieved: `M2.achieved: hello world response logic implemented and verified locally`
  - **M3 — Agent Deployed and Accessible**: Emit when the agent successfully handles its first request — Achieved: `M3.achieved: agent deployed and responding via Joule Studio runtime`
- [x] Verify `bootstrap(app)` is called after `app = server.build()` in `main.py`

---

## MCP Tool Integration

> This agent has no SAP API integrations and no MCP tool dependencies. **Skip all MCP tasks.**

---

## Testing

- [x] `conftest.py` only sets `IBD_TESTING=true`
- [x] Write one integration test in `assets/hello-world-agent/tests/` asserting "Hello World" response
- [x] Run `pytest` from `assets/hello-world-agent/` — 60/60 tests passed, 83% coverage
- [x] Run `pytest` again from `assets/hello-world-agent/` (no args) to generate final `test_report.json`
- [x] Verify `test_report.json` exists in `assets/hello-world-agent/` ✓
