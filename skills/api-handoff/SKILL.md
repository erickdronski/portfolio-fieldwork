---
name: api-handoff
description: Design a read-only agent tool around one documented API operation and sanitized fixtures. Produce an MCP tool contract, field mappings and offline acceptance cases for an implementation handoff.
---

# API handoff

Choose one question an agent should answer and the smallest documented read that supplies it. The handoff should let an engineer implement the adapter and a peer evaluate its behavior with local fixtures.

## Write the contract

1. Record the upstream method, fixed route, accepted parameters, response shape and known failure responses from the supplied contract. Keep fixture observations separate from behavior the specification guarantees. If the upstream meaning of “missing” is unknown, leave that mapping open.
2. Define the proposed tool’s name, purpose, input schema and result fields. Decide which source fields answer the question and which stay upstream. Document optional, nullable and absent fields wherever the difference affects the caller.
3. Map each accepted argument to its upstream position and each output field to its source. Keep routing decisions inside the adapter. A lookup by ID rarely requires the agent to supply a hostname, method, or credentials.
4. Give the engineer distinguishable outcomes for a successful lookup, an absent record, invalid input, and an unavailable upstream when documented. Keep JSON-RPC envelope errors separate from errors reported by the named MCP tool. Indicate how the caller can recover.
5. Use a local fixture to specify expected outputs, upstream call counts and allowed methods. Describe the read-only behavior explicitly. MCP’s `readOnlyHint` communicates intent to clients. The adapter’s implementation and its permitted operations determine the actual behavior.

Return an implementable contract, a worked call and a small acceptance matrix. Mark proposed cases as pending until someone runs an implementation. Use the [worked example](references/example.md) for a fixture, tool declaration and a complete request/response pair.

The OpenAPI specification defines HTTP operations and responses. The versioned MCP tools reference documents input schemas, structured outputs and tool errors. [OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html) · [MCP tools, 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)
