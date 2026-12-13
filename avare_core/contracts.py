"""Versioned, dependency-free contracts shared by AVARE MEDIA AI modules.

These models validate data exchanged between OIP, Social Media Agent,
and Automation. They intentionally do not perform network or platform actions.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Any, Literal, Mapping
import json
import math
import re


TaskStatus = Literal[
    "queued", "needs_review", "approved", "running",
    "completed", "failed", "cancelled",
]
DataOrigin = Literal["manual", "api", "import"]


def _required_text(value: str, field_name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be a non-empty string")


def _identifier(value: str, field_name: str) -> None:
    _required_text(value, field_name)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
        raise ValueError(f"{field_name} contains unsupported characters")


def _aware_datetime(value: str, field_name: str) -> None:
    _required_text(value, field_name)
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field_name} must be an ISO-8601 datetime") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field_name} must include a timezone")


def _json_object(value: Mapping[str, Any], field_name: str) -> None:
    if not isinstance(value, Mapping):
        raise ValueError(f"{field_name} must be an object")
    try:
        json.dumps(dict(value), allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must contain JSON-compatible values") from exc


@dataclass(frozen=True, slots=True)
class OpportunitySignal:
    """Normalized opportunity signal emitted by OIP."""

    signal_id: str
    source: str
    title: str
    observed_at: str
    score: float | None = None
    attributes: Mapping[str, Any] = field(default_factory=dict)
    schema_version: str = "1.0"

    def __post_init__(self) -> None:
        _identifier(self.signal_id, "signal_id")
        _required_text(self.source, "source")
        _required_text(self.title, "title")
        _aware_datetime(self.observed_at, "observed_at")
        _required_text(self.schema_version, "schema_version")
        if self.score is not None:
            if isinstance(self.score, bool) or not isinstance(self.score, (int, float)):
                raise ValueError("score must be a number between 0 and 100")
            if not math.isfinite(self.score) or not 0 <= self.score <= 100:
                raise ValueError("score must be a finite number between 0 and 100")
        _json_object(self.attributes, "attributes")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class SocialMetricSnapshot:
    """A timestamped set of social-account metrics with explicit data provenance."""

    account_id: str
    platform: str
    captured_at: str
    metrics: Mapping[str, int | float]
    data_origin: DataOrigin
    schema_version: str = "1.0"

    def __post_init__(self) -> None:
        _identifier(self.account_id, "account_id")
        _required_text(self.platform, "platform")
        _aware_datetime(self.captured_at, "captured_at")
        _required_text(self.schema_version, "schema_version")
        if self.data_origin not in ("manual", "api", "import"):
            raise ValueError("data_origin must be manual, api, or import")
        if not isinstance(self.metrics, Mapping) or not self.metrics:
            raise ValueError("metrics must be a non-empty object")
        for name, value in self.metrics.items():
            _required_text(name, "metric name")
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"metric {name} must be numeric")
            if not math.isfinite(value) or value < 0:
                raise ValueError(f"metric {name} must be finite and non-negative")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class WorkflowTask:
    """Automation task with an explicit human-approval gate when required."""

    task_id: str
    module: str
    action: str
    status: TaskStatus
    created_at: str
    approval_required: bool = False
    approved_by: str | None = None
    payload: Mapping[str, Any] = field(default_factory=dict)
    schema_version: str = "1.0"

    def __post_init__(self) -> None:
        _identifier(self.task_id, "task_id")
        _required_text(self.module, "module")
        _required_text(self.action, "action")
        _aware_datetime(self.created_at, "created_at")
        _required_text(self.schema_version, "schema_version")
        if self.status not in (
            "queued", "needs_review", "approved", "running",
            "completed", "failed", "cancelled",
        ):
            raise ValueError("unsupported task status")
        if self.approved_by is not None:
            _required_text(self.approved_by, "approved_by")
        if self.approval_required and self.status in ("running", "completed"):
            if not self.approved_by:
                raise ValueError(
                    "task requires an identified human approver before execution"
                )
        _json_object(self.payload, "payload")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class AuditRecord:
    """Append-only audit event contract for consequential workflow actions."""

    event_id: str
    actor: str
    action: str
    target_id: str
    occurred_at: str
    outcome: Literal["success", "denied", "failure"]
    details: Mapping[str, Any] = field(default_factory=dict)
    schema_version: str = "1.0"

    def __post_init__(self) -> None:
        _identifier(self.event_id, "event_id")
        _required_text(self.actor, "actor")
        _required_text(self.action, "action")
        _identifier(self.target_id, "target_id")
        _aware_datetime(self.occurred_at, "occurred_at")
        _required_text(self.schema_version, "schema_version")
        if self.outcome not in ("success", "denied", "failure"):
            raise ValueError("outcome must be success, denied, or failure")
        _json_object(self.details, "details")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
