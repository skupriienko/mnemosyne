"""Fuzz tests for ZPD pacer, FSRS inputs, and MCP 4 MiB guard."""

from __future__ import annotations

import io

import pytest

from pals_protege_mnemosyne_pacer.engine import schedule_fsrs_review, step_zpd_pacer
from pals_protege_mnemosyne_pacer.mcp_server import MAX_MESSAGE_BYTES, serve_stdio


def test_fuzz_out_of_range_pacer_raises_value_error() -> None:
    with pytest.raises(ValueError):
        step_zpd_pacer(success_rate=1.5, current_difficulty=0.5)
    with pytest.raises(ValueError):
        step_zpd_pacer(success_rate=0.5, current_difficulty=-0.1)


def test_fuzz_invalid_fsrs_params_raise_value_error() -> None:
    with pytest.raises(ValueError):
        schedule_fsrs_review(stability=0.0, difficulty=5.0, rating=3, elapsed_days=1.0)
    with pytest.raises(ValueError):
        schedule_fsrs_review(stability=5.0, difficulty=5.0, rating=5, elapsed_days=1.0)


def test_fuzz_mcp_oversized_frame_rejected() -> None:
    oversized = b"{" + b"x" * (MAX_MESSAGE_BYTES + 16) + b"\n"
    in_buf = io.BytesIO(oversized)
    out_buf = io.BytesIO()
    serve_stdio(stdin=in_buf, stdout=out_buf)
    output = out_buf.getvalue().decode("utf-8")
    assert '"error"' in output
    assert "4 MiB" in output
