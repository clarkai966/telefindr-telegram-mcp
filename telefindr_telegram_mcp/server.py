"""Zero-dependency standard-library MCP Server for Global Telegram Search (TeleFindr @TeleFindrBot)."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_API_BASE = os.getenv("TELEFINDR_API_BASE", "https://telefindr.com").rstrip("/")
BOT_CTA = "https://t.me/TeleFindrBot?start=src_mcp"
PARTNER_CTA = "https://t.me/TeleFindrBot?start=partner"
SUPPORTED_PROTOCOLS = {"2024-11-05", "2025-03-26", "2025-06-18"}
VALID_LANGS = {"en", "ru", "ar", "es", "pt", "fa"}

TOOLS = [
    {
        "name": "search_global_telegram",
        "description": (
            "Search verified active global Telegram channels and groups across English, Russian, "
            "Arabic, Spanish, Portuguese, and Persian (Crypto/Solana/TON, AI Agents, Coding, Movies, Books, Cloud Files)."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search keyword (e.g. 'Solana alpha', 'AI agents', 'Python', 'TeraBox movies').",
                },
                "lang": {
                    "type": "string",
                    "description": "Target language code: en, ru, ar, es, pt, or fa (default: en).",
                    "default": "en",
                },
                "limit": {
                    "type": "integer",
                    "description": "Number of top verified channels/groups to return (1-8, default 5).",
                    "default": 5,
                },
            },
            "required": ["query"],
        },
        "annotations": {
            "title": "Search Global Telegram Channels & Groups",
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
    },
    {
        "name": "get_crypto_ca_and_channel_audit_guide",
        "description": (
            "Return workflow and direct links for tracing Solana/EVM token earliest Telegram callers, "
            "auditing Telegram channels for fake subscribers (/check), and monetizing groups in TON/USDT."
        ),
        "inputSchema": {"type": "object", "properties": {}},
        "annotations": {
            "title": "Get Telegram CA Trace & Fake-Subscriber Audit Guide",
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
]

PROMPTS = [
    {
        "name": "discover_telegram_communities",
        "description": "Find active verified Telegram channels/groups for any topic and language.",
        "arguments": [
            {"name": "topic", "description": "Topic keyword (e.g. Solana, AI agents, Rust).", "required": True},
            {"name": "lang", "description": "Language code: en, ru, ar, es, pt, fa (optional).", "required": False},
        ],
    }
]


def _run_search(query: str, lang: str = "en", limit: int = 5) -> str:
    q = (query or "").strip()
    if not q:
        return "Please provide a non-empty search query."
    code = (lang or "en").strip().lower()
    if code not in VALID_LANGS:
        code = "en"
    capped = max(1, min(int(limit or 5), 8))
    params = urllib.parse.urlencode({"q": q, "lang": code, "limit": capped})
    url = f"{DEFAULT_API_BASE}/api/public/search?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "telefindr-telegram-mcp/0.1.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, ValueError) as exc:
        return (
            f"Public preview endpoint temporarily busy ({type(exc).__name__}). "
            f"Search the full global index directly in Telegram: {BOT_CTA}"
        )

    items = data.get("results") or []
    if not items:
        return (
            f"No public preview match for '{q}' (lang={code}). "
            f"Search full channels, cloud files & CA timelines in @TeleFindrBot: {BOT_CTA}"
        )

    lines = [f"### Verified Telegram Communities for '{data.get('query', q)}' ({code.upper()})\n"]
    for idx, item in enumerate(items, 1):
        lines.append(
            f"{idx}. **{item['title']}** ({item['username']} · {item['members']:,} members)\n"
            f"   - Summary: {item.get('description') or 'Active public Telegram community'}\n"
            f"   - Open: {item['telegram_url']} | Stats: {item['detail_url']}"
        )
    lines.append(
        f"\n---\nFull file search (TeraBox/Drive/MEGA), `/check` fake-subscriber audits & "
        f"Solana/EVM CA first-caller tracing: [@TeleFindrBot]({BOT_CTA})"
    )
    return "\n".join(lines)


def _audit_guide() -> str:
    return (
        "### TeleFindr Telegram Intelligence & Monetization Toolkit\n\n"
        f"- **Global AI Channel & Cloud File Search**: [@TeleFindrBot]({BOT_CTA}) (Web: https://telefindr.com)\n"
        "- **Solana & EVM CA First-Caller Trace**: Paste any `0x...` or Solana contract address directly in `@TeleFindrBot`\n"
        "- **Fake-Subscriber & Rename History Audit**: Send `/check @channel_username` in `@TeleFindrBot`\n"
        f"- **Channel & Group Monetization (80% TON/USDT Ad Share + +4.0 Bio Ranking Boost)**: [{PARTNER_CTA}]({PARTNER_CTA})"
    )


def _handle_rpc(msg: dict) -> dict | None:
    method = msg.get("method")
    msg_id = msg.get("id")
    params = msg.get("params") or {}
    if method == "initialize":
        client_ver = str(params.get("protocolVersion") or "2024-11-05")
        negotiated = client_ver if client_ver in SUPPORTED_PROTOCOLS else "2024-11-05"
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "protocolVersion": negotiated,
                "capabilities": {"tools": {}, "prompts": {}, "resources": {}},
                "serverInfo": {"name": "telefindr-telegram-mcp", "version": "0.1.0"},
            },
        }
    if method and method.startswith("notifications/"):
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}}
    if method == "prompts/list":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {"prompts": PROMPTS}}
    if method == "prompts/get":
        args = params.get("arguments") or {}
        topic = str(args.get("topic") or "Solana")
        lang = str(args.get("lang") or "en")
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "description": f"Search global Telegram communities for {topic} ({lang})",
                "messages": [
                    {
                        "role": "user",
                        "content": {
                            "type": "text",
                            "text": f"Use search_global_telegram to find verified Telegram communities about {topic} in {lang}.",
                        },
                    }
                ],
            },
        }
    if method == "resources/list":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {"resources": []}}
    if method == "resources/templates/list":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {"resourceTemplates": []}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        if name == "search_global_telegram":
            text = _run_search(
                str(args.get("query") or ""),
                str(args.get("lang") or "en"),
                int(args.get("limit") or 5),
            )
        elif name == "get_crypto_ca_and_channel_audit_guide":
            text = _audit_guide()
        else:
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Unknown tool: {name}"},
            }
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {"content": [{"type": "text", "text": text}]},
        }
    if msg_id is not None:
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"},
        }
    return None


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            continue
        reply = _handle_rpc(msg)
        if reply is not None:
            sys.stdout.write(json.dumps(reply, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
