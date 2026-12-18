# TeleFindr Global Telegram Search MCP Server

[![clarkai966/telefindr-telegram-mcp MCP server](https://glama.ai/mcp/servers/clarkai966/telefindr-telegram-mcp/badges/score.svg)](https://glama.ai/mcp/servers/clarkai966/telefindr-telegram-mcp)
![TeleFindr Verified Index](https://telefindr.com/badge/machinelearning9.svg)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-clarkai966-telefindr-telegram-mcp-29a57a3a/badge.svg)](https://www.tensorblock.co/mcp/servers/github-clarkai966-telefindr-telegram-mcp-29a57a3a)


Zero-dependency **Model Context Protocol (MCP)** server — plus a **Zero-Install Remote Streamable HTTP MCP Endpoint (`https://telefindr.com/mcp`)** — enabling Claude, Cursor, Windsurf, Cline, and AI agents to search **3.1M+ verified active global Telegram channels, groups & 156M+ indexed posts** across **English, Russian, Arabic, Spanish, Portuguese, and Persian** via [TeleFindr](https://telefindr.com) ([@TeleFindrBot](https://t.me/TeleFindrBot?start=src_mcp)).

## Option 1: Zero-Install Remote MCP (`Streamable HTTP`)

Connect directly with **no local installation or API key required**:

- **Remote MCP Endpoint**: `https://telefindr.com/mcp`

```json
{
  "mcpServers": {
    "telefindr-remote": {
      "url": "https://telefindr.com/mcp"
    }
  }
}
```

## Option 2: Local `stdio` Setup (Claude Desktop / Cursor)

100% Python standard library — zero external dependencies:

```json
{
  "mcpServers": {
    "telefindr-telegram": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/clarkai966/telefindr-telegram-mcp", "telefindr-telegram-mcp"]
    }
  }
}
```

## Available MCP Tools
- `search_telegram` / `search_global_telegram(query, lang="en", limit=8)` — Search verified public Telegram channels, supergroups, TeraBox/Drive/Mega cloud files, and technical communities across `en`, `ru`, `ar`, `es`, `pt`, `fa` with real subscriber & engagement-rate (ERR) metrics.
- `get_crypto_ca_and_channel_audit_guide()` — Trace earliest Solana/EVM smart-contract (`CA`) callers, run `/check` fake-subscriber X-Ray audits, and access 80% TON/USDT revenue sharing.

## Ecosystem & Free Creator Growth Suite
- **Web Search Engine & Directory**: [https://telefindr.com](https://telefindr.com)
- **Telegram Mini App**: [https://telefindr.com/miniapp](https://telefindr.com/miniapp) ([@TeleFindrBot](https://t.me/TeleFindrBot?start=src_mcp))
- **Free Channel Owner Toolkit** (Giveaway Draw Bot `@TeleFindrDrawBot`, Folder Packager `@TeleFindrPackBot`, Paid VIP Manager `@TeleFindrVipBot`, + 7-Day Free Featured Search Pin on group mount): [https://telefindr.com/tools/en](https://telefindr.com/tools/en)
- **Daily Trending Channel Digest**: [https://telefindr.com/digest/en](https://telefindr.com/digest/en) | [Russian Digest](https://telefindr.com/digest/ru) | [Arabic Digest](https://telefindr.com/digest/ar)
- **Competitor & OSINT Benchmarks**: [Best Telegram Search Engines 2026](https://telefindr.com/compare/en/best-telegram-search-engines) | [Telegram Fake Subscriber Checker](https://telefindr.com/compare/en/telegram-fake-subscriber-checker)
- **Browser Userscript (`t.me` X-Ray Bar)**: [`userscript/telegram-xray-search.user.js`](https://raw.githubusercontent.com/clarkai966/telefindr-telegram-mcp/main/userscript/telegram-xray-search.user.js)
- **Embed Live SVG Channel Trust Badge**: `https://telefindr.com/badge/<channel_username>.svg`

## License
MIT
