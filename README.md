# TeleFindr Global Telegram Search MCP Server

[![clarkai966/telefindr-telegram-mcp MCP server](https://glama.ai/mcp/servers/clarkai966/telefindr-telegram-mcp/badges/score.svg)](https://glama.ai/mcp/servers/clarkai966/telefindr-telegram-mcp)

Zero-dependency Model Context Protocol (MCP) server allowing Claude Desktop, Cursor, Windsurf, and AI agents to search verified active global Telegram channels & groups across **English, Russian, Arabic, Spanish, Portuguese, and Persian** via [TeleFindr](https://telefindr.com) (`@TeleFindrBot`).

## Tools
- `search_global_telegram(query, lang="en", limit=5)` — Search verified public Telegram communities across `en`, `ru`, `ar`, `es`, `pt`, `fa`.
- `get_crypto_ca_and_channel_audit_guide()` — Trace earliest Solana/EVM token callers, run `/check` fake-subscriber audits, and access 80% TON/USDT group monetization.

## Quick Setup (Claude Desktop / Cursor)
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

## Links
- Telegram Bot: [@TeleFindrBot](https://t.me/TeleFindrBot?start=src_mcp)
- Web Directory: [https://telefindr.com](https://telefindr.com)
- License: MIT
