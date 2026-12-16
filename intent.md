# Hello World Agent

A simple demo AI agent that responds with "Hello World" to any user message.
This is test commit
This is commit from git
This is commit from dev system

## Business challenge

Build a minimal AI agent on SAP BTP that always responds with "Hello World". The purpose is to explore and learn how agents work before extending with real functionality.

## Business Goals & Success Criteria

| Metric | Baseline | Target | Timeline | Process / Capability | Source |
|--------|----------|--------|----------|----------------------|--------|
| Agent responds "Hello World" to any user message | No agent deployed | 100% of messages receive "Hello World" response | — | Demo agent deployment | user |

## Key Milestones

1. **Agent scaffold created** — project structure, dependencies, and entry point in place
2. **Hello World logic implemented** — agent returns "Hello World" for any input
3. **Agent deployed** — agent is live and accessible via SAP Joule / A2A protocol

## Business Architecture (RBA)

### End-to-End Process

Plan to Fulfill for Digital Assets

### Process Hierarchy

```
Plan to Fulfill for Digital Assets (E2E)
└── Make to Release (software product)
    └── Operate production of digital products (BPS-347_009)
        └── Develop, build and integrate digital assets
        └── Prepare digital asset operations
```

### Summary

Building a simple demo AI agent maps to the digital product development and operation sub-process, covering the creation, build, and deployment of a digital software asset.

## Fit Gap Analysis

| Requirement (business) | Standard asset(s) found | API ORD ID | MCP Server ORD ID | MCP Server Version | Webhook API ORD ID | Data Product ORD ID | Gap? | Notes / assumptions |
|------------------------|------------------------|------------|-------------------|--------------------|--------------------|---------------------|------|---------------------|
| Build and deploy an AI agent | SAP Business Application Studio (dev tooling) | — | — | — | — | — | No | Custom Python agent using SAP AI Core runtime; no external API integration needed for hello world |

### Key findings

- No standard SAP product covers a custom "Hello World" agent out of the box — a custom Python agent is the right fit.
- All discovered APIs are unavailable (no principal propagation support), so no external API integration is used.
- SAP Business Application Studio supports the development lifecycle but is not required; the agent is built in the Joule Studio environment.
- The solution is intentionally minimal — no MCP tools, no data sources, no workflows needed.
- This agent serves as a foundation to be extended with real capabilities later.

## Recommendations

### Simple Hello World Demo Agent

#### Executive Summary

Deploy a minimal Python A2A agent that always replies "Hello World"

#### Recommended Solution

A lightweight Python agent built using the SAP A2A protocol. The agent has a single behaviour: return "Hello World" in response to any user message. It will be deployed to SAP BTP using the Joule Studio runtime.

#### Recommended solution category

AI Agent

#### Intent fit
95%
