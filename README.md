# ATS Hiring-Signal Feed — MCP, n8n, Clay & Python Starter Kit

Drop-in integration templates for tracking open roles and deterministic company hiring signals across **Greenhouse**, **Lever (US & EU)**, and **Ashby** using one normalized schema — powered by the [`hachimi/ats-hiring-signal-feed`](https://apify.com/hachimi/ats-hiring-signal-feed) Apify Actor & hosted MCP server.

- **Apify Store**: https://apify.com/hachimi/ats-hiring-signal-feed
- **1-Click Live Example Task**: https://apify.com/hachimi/ats-hiring-signal-feed/examples/track-tech-hiring-signals-greenhouse-lever-ashby
- **Hosted MCP Endpoint**: `https://mcp.apify.com/?tools=actors%2Cdocs%2Chachimi%2Fats-hiring-signal-feed`

## Why teams use this workflow

| Need | How it works |
|---|---|
| **One schema across 3 ATS platforms** | Pass bare tokens (`discord`, `zoox`, `zapier`) or full careers URLs; auto-detects Greenhouse, Lever (US/EU), and Ashby with zero proxies or browser overhead. |
| **Delta mode (pay only for new roles)** | Set `"mode": "new_since_last_run"` on a weekly or daily schedule to receive only newly posted jobs since the last run. |
| **Deterministic company hiring signals** | One roll-up record per company: `openRoles`, `newLast7d`, `newSinceLastRun`, `byDepartment`, `remoteShare`, `seniorityMix`, and `medianSalaryByCurrency` (published ranges only — never guessed). |
| **Agent-ready via Apify MCP** | Connect directly to Claude Desktop, Cursor, or any MCP client in 60 seconds. |

## 1. Connect to Claude Desktop / Cursor (MCP)

Copy [`mcp/claude_desktop_config.json`](./mcp/claude_desktop_config.json) and add your `APIFY_TOKEN`:

```json
{
  "mcpServers": {
    "apify-ats-hiring-signals": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp.apify.com/?tools=actors%2Cdocs%2Chachimi%2Fats-hiring-signal-feed",
        "--header",
        "Authorization: Bearer ${APIFY_TOKEN}"
      ]
    }
  }
}
```

Example prompts once connected:
- *"Fetch hiring signals for `discord`, `zoox`, and `zapier` — which company opened the most senior engineering roles in the last 7 days?"*
- *"List remote sales or RevOps jobs posted at `ashby` with published USD salary ranges."*

## 2. Import into n8n (Scheduled Weekly Delta)

Import [`n8n/weekly-ats-hiring-signals-delta.json`](./n8n/weekly-ats-hiring-signals-delta.json) into n8n and set two environment variables:
- `APIFY_TOKEN`: Your Apify API token
- `SLACK_WEBHOOK_URL` (optional): Incoming webhook URL for weekly hiring-velocity alerts

## 3. Run from Python

```bash
pip install apify-client
export APIFY_TOKEN="your_token"
python examples/python_quickstart.py
```

See [`examples/python_quickstart.py`](./examples/python_quickstart.py) and [`examples/sample_output.json`](./examples/sample_output.json).

## Transparent Pay-Per-Event Pricing (Apify Store)

| Event | Price (USD) | Notes |
|---|---:|---|
| `apify-actor-start` | `$0.003` | Once per run |
| `job-record` (full) | `$1.50 / 1,000` | Normalized job with plain-text description |
| `job-lite` | `$0.70 / 1,000` | Normalized job without description (`includeDescription: false` or compliance opt-out) |
| `company-hiring-signal` | `$0.01 / company` | Full deterministic company hiring-velocity roll-up |

Warnings (e.g., `unknown_token` 404) are never billed.

## License

MIT — these starter templates and integration recipes are free to use and modify.
