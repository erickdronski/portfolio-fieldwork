# Read one workshop pattern

This fictional, offline exercise needs no service, account, or credentials. The upstream contract and canned responses below are the inputs. The MCP interface in the worked output is a proposed implementation.

## Input

A facilitator asks an assistant for the title and estimated duration of one public workshop pattern. The upstream team supplies contract A1 for `GET /v1/patterns/{id}`. An ID consists of `fw-` plus four ASCII digits. The response is JSON. A1 guarantees a string title and an integer duration in minutes, or null if the duration is unset. A 404 means no public record for that ID. A 503 means the catalog is temporarily unavailable. A1 requires no other operation.

| Fixture ID | Request | Status | Response body |
| --- | --- | ---: | --- |
| F1 | `GET /v1/patterns/fw-0042` | 200 | `{"id":"fw-0042","title":"Map the handoff","minutes":25,"editor_note":"Illustrative draft note"}` |
| F2 | `GET /v1/patterns/fw-0999` | 404 | `{"code":"no_public_record"}` |
| F3 | `GET /v1/patterns/fw-0060` | 200 | `{"id":"fw-0060","title":"Choose a baseline","minutes":null}` |
| F4 | `GET /v1/patterns/fw-0042` during fixture outage | 503 | `{"code":"unavailable"}` |

## Worked output

Implement `get_workshop_pattern` over A1. A valid argument produces one GET to the configured catalog. Project the result onto three named fields. Keep the upstream editing note inside the catalog.

```json
{
  "name": "get_workshop_pattern",
  "description": "Look up a public workshop pattern by ID. Returns its title and planned duration in minutes.",
  "inputSchema": {
    "type": "object",
    "properties": {"id": {"type": "string", "pattern": "^fw-[0-9]{4}$", "minLength": 7, "maxLength": 7}},
    "required": ["id"],
    "additionalProperties": false
  },
  "outputSchema": {
    "type": "object",
    "properties": {
      "id": {"type": "string"},
      "title": {"type": "string"},
      "durationMinutes": {"type": ["integer", "null"]}
    },
    "required": ["id", "title", "durationMinutes"],
    "additionalProperties": false
  },
  "annotations": {"readOnlyHint": true}
}
```

The `id` argument fills the one path parameter. Map response `id` and `title` directly and rename `minutes` to `durationMinutes`. Preserve null as “duration unset.” A zero would mean a recorded duration of zero. Reject a malformed success response as an upstream data error so an absent field cannot silently acquire either meaning.

**Example call**

```json
{"jsonrpc":"2.0","id":7,"method":"tools/call","params":{"name":"get_workshop_pattern","arguments":{"id":"fw-0042"}}}
```

**Expected result for F1**

```json
{
  "jsonrpc": "2.0",
  "id": 7,
  "result": {
    "content": [{"type":"text","text":"{\"id\":\"fw-0042\",\"title\":\"Map the handoff\",\"durationMinutes\":25}"}],
    "structuredContent": {"id":"fw-0042","title":"Map the handoff","durationMinutes":25}
  }
}
```

**Acceptance cases for the implementer**

| Input or fixture | Expected caller outcome | Expected recorded upstream calls |
| --- | --- | --- |
| F1, valid ID | Exact three-field success object above, with the same values in the text representation. | One GET on the F1 route. |
| F2, valid but absent | Tool result with `isError: true` and text explaining that there is no public record for this ID. Caller can check the ID. | One GET on the F2 route. |
| F3, duration unset | Successful result with `durationMinutes: null`. | One GET on the F3 route. |
| Arguments `{"id":"fw-42"}` | Tool result with `isError: true` explaining the four-digit format. | Zero. |
| Arguments `{}` | Tool result with `isError: true` explaining that an ID is required. | Zero. |
| F4, catalog unavailable | Tool result with `isError: true` explaining temporary unavailability. The caller can try later. | One GET on the F4 route. |
| Two F1 calls in succession | Both yield the same public fields. The fixture’s before/after records match exactly. | Two GETs on the F1 route, zero write operations. |

Run these as adapter tests with a recording fixture. The table specifies expected behavior. It makes no assertion about a deployed service.
