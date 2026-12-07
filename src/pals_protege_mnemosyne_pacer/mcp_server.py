"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for pals-protege-mnemosyne-pacer."""

from __future__ import annotations

import json
import sys
from typing import Any, BinaryIO

from pals_protege_mnemosyne_pacer.engine import (
    ENGINE_VERSION,
    compute_canonical_receipt,
    evaluate_feynman_explanation,
    generate_cloze_challenges,
    schedule_fsrs_review,
    step_zpd_pacer,
    synthesize_curriculum,
)
from pals_protege_mnemosyne_pacer.license_guard import LicenseError, require_license
from pals_protege_mnemosyne_pacer.models import SkillNode

MCP_PROTOCOL_VERSION = "2026-07-28"
MAX_MESSAGE_BYTES = 4 * 1024 * 1024  # 4 MiB frame guard

TOOLS_SPEC: list[dict[str, Any]] = [
    {
        "name": "synthesize_skill_curriculum",
        "description": "Synthesize a topological skill-DAG curriculum plan.",
        "inputSchema": {
            "type": "object",
            "properties": {"skills": {"type": "array", "items": {"type": "object"}}},
            "required": ["skills"],
        },
    },
    {
        "name": "evaluate_feynman_explanation",
        "description": "Evaluate Feynman explanation completeness and causal connectors.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "explanation_text": {"type": "string"},
                "required_concepts": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["explanation_text", "required_concepts"],
        },
    },
    {
        "name": "generate_cloze_challenges",
        "description": "Generate deterministic active-recall cloze deletion cards from notes.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "text": {"type": "string"},
                "max_cards": {"type": "integer", "default": 5},
            },
            "required": ["text"],
        },
    },
    {
        "name": "step_zpd_pacer",
        "description": "Compute ZPD difficulty PID step based on learner success rate.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "success_rate": {"type": "number"},
                "current_difficulty": {"type": "number"},
                "target_mastery": {"type": "number", "default": 0.8},
            },
            "required": ["success_rate", "current_difficulty"],
        },
    },
    {
        "name": "schedule_fsrs_review",
        "description": "Compute FSRS next stability, difficulty, retrievability, and interval.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "stability": {"type": "number"},
                "difficulty": {"type": "number"},
                "rating": {"type": "integer"},
                "elapsed_days": {"type": "number"},
            },
            "required": ["stability", "difficulty", "rating", "elapsed_days"],
        },
    },
]


def _call_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "synthesize_skill_curriculum":
        skills = tuple(
            SkillNode(
                skill_id=str(s["skill_id"]),
                title=str(s.get("title", s["skill_id"])),
                prerequisites=tuple(str(p) for p in s.get("prerequisites", [])),
                mastered=bool(s.get("mastered", False)),
                estimated_minutes=int(s.get("estimated_minutes", 30)),
            )
            for s in arguments["skills"]
        )
        out = synthesize_curriculum(skills).to_dict()
        out["receipt_sha256"] = compute_canonical_receipt(out)
        return out

    if name == "evaluate_feynman_explanation":
        rep = evaluate_feynman_explanation(
            str(arguments["explanation_text"]),
            tuple(str(c) for c in arguments["required_concepts"]),
        )
        return rep.to_dict()

    if name == "generate_cloze_challenges":
        cards = generate_cloze_challenges(
            str(arguments["text"]),
            max_cards=int(arguments.get("max_cards", 5)),
        )
        return {"card_count": len(cards), "cards": [c.to_dict() for c in cards]}

    if name == "step_zpd_pacer":
        return step_zpd_pacer(
            success_rate=float(arguments["success_rate"]),
            current_difficulty=float(arguments["current_difficulty"]),
            target_mastery=float(arguments.get("target_mastery", 0.80)),
        ).to_dict()

    if name == "schedule_fsrs_review":
        return schedule_fsrs_review(
            stability=float(arguments["stability"]),
            difficulty=float(arguments["difficulty"]),
            rating=int(arguments["rating"]),
            elapsed_days=float(arguments["elapsed_days"]),
        ).to_dict()

    raise KeyError(f"Unknown tool: {name}")


def handle_jsonrpc_request(request: dict[str, Any]) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request and return a response dict (or None for notify)."""
    req_id = request.get("id")
    method = request.get("method")
    params = request.get("params") or {}

    if not isinstance(method, str):
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32600, "message": "Invalid Request: missing method."},
        }

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {
                    "name": "pals-protege-mnemosyne-pacer-mcp",
                    "version": ENGINE_VERSION,
                },
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS_SPEC}}

    if method == "tools/call":
        try:
            require_license()
        except LicenseError as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32002, "message": str(exc)},
            }
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": "Invalid tools/call parameters."},
            }
        try:
            result = _call_tool(tool_name, arguments)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(result)}],
                    "isError": False,
                },
            }
        except KeyError as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": str(exc)},
            }
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                    "isError": True,
                },
            }

    if req_id is None:
        return None
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def _read_framed_message(stream: BinaryIO) -> bytes | None:
    """Read either a Content-Length framed or newline-delimited message with 4 MiB guard."""
    first_line = stream.readline(MAX_MESSAGE_BYTES + 1)
    if not first_line:
        return None
    if len(first_line) > MAX_MESSAGE_BYTES:
        raise ValueError("Payload exceeds 4 MiB maximum message size.")

    stripped = first_line.strip()
    if not stripped:
        return b""

    if stripped.lower().startswith(b"content-length:"):
        _, _, len_val = stripped.partition(b":")
        content_length = int(len_val.strip())
        if content_length < 0 or content_length > MAX_MESSAGE_BYTES:
            raise ValueError(f"Content-Length {content_length} exceeds 4 MiB guard.")
        while True:
            hdr = stream.readline(MAX_MESSAGE_BYTES + 1)
            if not hdr or hdr in {b"\r\n", b"\n"}:
                break
        body = stream.read(content_length)
        if len(body) != content_length:
            raise ValueError("Truncated Content-Length body.")
        return body

    return stripped


def serve_stdio(
    stdin: BinaryIO | None = None,
    stdout: BinaryIO | None = None,
) -> int:
    """Run the MCP 2026-07-28 stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin.buffer
    out_stream = stdout or sys.stdout.buffer

    while True:
        try:
            raw = _read_framed_message(in_stream)
        except ValueError as exc:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": str(exc)},
            }
            out_stream.write((json.dumps(err_resp) + "\n").encode("utf-8"))
            out_stream.flush()
            continue

        if raw is None:
            break
        if not raw:
            continue

        try:
            req = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
            out_stream.write((json.dumps(err_resp) + "\n").encode("utf-8"))
            out_stream.flush()
            continue

        if not isinstance(req, dict):
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Invalid Request: expected JSON object."},
            }
            out_stream.write((json.dumps(err_resp) + "\n").encode("utf-8"))
            out_stream.flush()
            continue

        resp = handle_jsonrpc_request(req)
        if resp is not None:
            out_stream.write((json.dumps(resp) + "\n").encode("utf-8"))
            out_stream.flush()

    return 0


def main() -> int:
    """MCP server CLI entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
