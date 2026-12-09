## Purpose

[Model Context Protocol (MCP)](https://modelcontextprotocol.io/) servers and pages that register [WebMCP](https://webmachinelearning.github.io/webmcp/) tools for compatible browser agents. Entries describe how to access and authenticate to blockchain- or Web3-related tools and what capabilities they expose.

## Storage path

`references/offers/mcpservers.csv` — canonical source for all new MCP server offers.

`listings/specific-networks/<network_name>/mcpservers.csv` — use `!offer:<slug>` references and only specify network-specific overrides when needed.

`listings/all-networks/mcpservers.csv` — use for offers that should appear in every network output (for example documentation or network-agnostic hosted endpoints).

## When to add

* Create or update the canonical row in `references/offers/mcpservers.csv` first.
* In listings, use `!offer:<slug>` and fill only columns that must override the offer.
* The server is maintained, documented, and materially useful for Web3 developers or on-chain workflows.
* Prefer listing a server under networks where its tools are known to apply; use `listings/all-networks/mcpservers.csv` when the same hosted or generic offer should propagate everywhere.

For `webmcp`, verify from first-party documentation or source code that the page registers tools. List the browser tools separately from a provider’s remote MCP server when they offer a documented access method or capability of their own. An ordinary site or a web interface to an existing MCP server is insufficient on its own.

## Example

```csv
slug,provider,offer,actionButtons,serverType,hostingType,transportType,mcpEndpoint,authType,credentialKey,selfHostedCommand,selfHostedArgs,selfHostedRequiredEnvVars,x402,onChainWrite,agentSkills,tag,description,planType,planName,price,trial,starred
example-mcp,ExampleOrg,,"[""[Website](https://example.com)""]",apis,Self-hosted,stdio,,API Key,,npx,"[""-y"",""@example/mcp""]","[""EXAMPLE_API_KEY""]",FALSE,FALSE,"[""json-rpc-query""]","[""EVM"",""AI agents""]",Short one-sentence description.,Free,,$0,FALSE,FALSE
ethereum-example-mcp,,!offer:example-mcp,,,,,,,,,,,,,,,,,,,,
```

### Browser WebMCP example

The [Filecoin App](https://poc.filecoin.cloud/mainnet) registers WebMCP tools on the page. A compatible browser with WebMCP enabled through the origin trial can discover them. The setup tool opens a prefilled request for the user to review and submit. [Filecoin App documentation](https://github.com/filecoin-project/agents/blob/main/apps/filecoin-app/README.md#webmcp)

| Field | Filecoin App value |
| --- | --- |
| `hostingType` | `Browser page` |
| `transportType` | `webmcp` |
| `mcpEndpoint`, `selfHostedCommand`, `selfHostedArgs`, `selfHostedRequiredEnvVars` | Leave blank |
| `actionButtons` | [Open App](https://poc.filecoin.cloud/mainnet), [Docs](https://github.com/filecoin-project/agents/blob/main/apps/filecoin-app/README.md#webmcp) |

## Columns

### `slug`

Refer to [Common Columns](Common-Columns#slug).

### `provider`

Refer to [Common Columns](Common-Columns#provider).

### `offer`

Refer to [Common Columns](Common-Columns#offer).

### `actionButtons`

Refer to [Common Columns](Common-Columns#actionButtons).

For `webmcp`, use `Open App` or `Open Page` for the HTTPS page that registers the tools. Add a `Docs` button if the provider publishes usage instructions. Reserve `Send Requests` for direct endpoints.

### `serverType`

What kind of Web3 surface the MCP server primarily exposes.

**Blank**: No

**Format**: text

**Examples**: `apis`, `wallets`, `explorers`, `analytics`, `services`, `smart-contract`, `docs`

**Tips**:

* Pick the single best match. Documentation-only - use `docs`, developer-portal - use `services`.
* If the server wraps RPC or indexed APIs, use `apis`; block explorer data tools use `explorers`; oracle or market analytics use `analytics`, and so on.

### `hostingType`

Where the tools are available. Use `Self-hosted` for a process on the user’s machine, `Hosted` for a remote endpoint, and `Browser page` for tools registered by a web page.

**Blank**: No

**Format**: text

**Examples**: `Self-hosted`, `Hosted`, `Browser page`

### `transportType`

How a client or browser agent accesses the tools.

**Blank**: No

**Format**: text

**Examples**: `stdio` (local process), `http` (including streamable HTTP), `sse` (Server-Sent Events), `webmcp` (tools registered by a web page)

**Tips**:

* Use `stdio` for typical CLI / `npx` / local binary workflows.
* Use `http` or `sse` for remote URLs in `mcpEndpoint`.
* Use `webmcp` with `hostingType` set to `Browser page`. Put the page URL in `actionButtons` and leave `mcpEndpoint`, `selfHostedCommand`, `selfHostedArgs`, and `selfHostedRequiredEnvVars` blank.

### `mcpEndpoint`

Public or documented URL for hosted `http` / `sse` servers.

**Blank**: Yes (leave empty for `stdio` and `webmcp`)

**Format**: URL

### `authType`

How the user authenticates to the server or upstream API.

**Blank**: No

**Format**: text

**Examples**: `None`, `API Key`, `OAuth/PAT`

### `credentialKey`

Short identifier for the credential in client configuration (when a named key is used).

**Blank**: Yes

**Format**: text

**Examples**: `github`, `nansen`, `nodit`, `cryptoapis`

**Tips**:

* Leave blank when `authType` is `None` or when no stable key name is used in docs.

### `selfHostedCommand`

Used only for servers that can be self-hosted. Represents a command or a series of commands used to run an MCP server (for example `npx`, `uv`, `node`, `python`, `bunx`). Later used by AI agents to deploy self-hosted MCP servers if needed.

**Blank**: Yes

**Format**: text

### `selfHostedArgs`

Arguments passed to `selfHostedCommand`, as a JSON array of strings.

**Blank**: Yes

**Format**: JSON array (see [Style Guide — JSON columns](Style-Guide#json-columns))

### `selfHostedRequiredEnvVars`

Environment variable names the AI agent must set when deploying MCP server, as a JSON array of strings.

**Blank**: Yes

**Format**: JSON array

### `x402`

Whether the server integrates with [x402](https://www.x402.org/) (or similar) payment flows.

**Blank**: No

**Format**: `TRUE`/`FALSE` (see [Style Guide — Booleans](Style-Guide#booleans))

### `onChainWrite`

Whether tools can perform on-chain writes (transactions, broadcasts, contract deployments), not just reads.

**Blank**: No

**Format**: `TRUE`/`FALSE`

### `agentSkills`

Machine-oriented skill labels for discovery and filtering.

**Blank**: No

**Format**: JSON array of strings (often kebab-case identifiers)

**Examples**: `["wallet-management", "transaction-send", "defi-swap"]`

### `tag`

Refer to [Common Columns](Common-Columns#tag). Use for human-readable themes (chains, product areas, “AI agents”, and so on).

### `description`

Briefly describe what the tools do for users. For `webmcp`, include any documented browser requirements, feature flag or origin trial, and any sign-in or wallet requirements for using the tools.

**Blank**: No

**Format**: text

### `planType`

Refer to [Common Columns](Common-Columns#planType).

### `planName`

Refer to [Common Columns](Common-Columns#planName).

### `price`

Refer to [Common Columns](Common-Columns#price).

### `trial`

Refer to [Common Columns](Common-Columns#trial).

### `starred`

Refer to [Common Columns](Common-Columns#starred).
