"""End-to-end integration tests for CLI and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from pals_protege_mnemosyne_pacer.cli import main as cli_main
from pals_protege_mnemosyne_pacer.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_integration_cli_curriculum_and_fsrs(tmp_path: Path, capsys: object) -> None:
    skills_file = tmp_path / "skills.json"
    skills_file.write_text(
        json.dumps(
            {
                "skills": [
                    {"skill_id": "A", "prerequisites": [], "mastered": True},
                    {"skill_id": "B", "prerequisites": ["A"], "mastered": False},
                ]
            }
        ),
        encoding="utf-8",
    )
    assert cli_main(["curriculum", str(skills_file)]) == 0
    out_curr = json.loads(capsys.readouterr().out)  # type: ignore[attr-defined]
    assert out_curr["next_recommended_id"] == "B"

    assert (
        cli_main(
            [
                "fsrs",
                "--stability",
                "5.0",
                "--difficulty",
                "4.0",
                "--rating",
                "3",
                "--elapsed-days",
                "4",
            ]
        )
        == 0
    )


def test_integration_mcp_stdio_protocol_2026_07_28() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "step_zpd_pacer",
                "arguments": {"success_rate": 0.92, "current_difficulty": 0.5},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "schedule_fsrs_review",
                "arguments": {
                    "stability": 5.0,
                    "difficulty": 4.0,
                    "rating": 3,
                    "elapsed_days": 4.0,
                },
            },
        },
    ]
    raw_in = "\n".join(json.dumps(r) for r in requests) + "\n"
    in_buf = io.BytesIO(raw_in.encode("utf-8"))
    out_buf = io.BytesIO()
    assert serve_stdio(stdin=in_buf, stdout=out_buf) == 0

    lines = [json.loads(line) for line in out_buf.getvalue().decode("utf-8").splitlines() if line]
    assert len(lines) == 5
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert lines[1]["result"] == {}
    assert len(lines[2]["result"]["tools"]) >= 4

    pacer_res = json.loads(lines[3]["result"]["content"][0]["text"])
    assert pacer_res["zone_status"] == "TOO_EASY_STEP_UP"
    fsrs_res = json.loads(lines[4]["result"]["content"][0]["text"])
    assert fsrs_res["next_interval_days"] >= 1
