"""Shared contracts for AVARE MEDIA AI.

This package is an early, dependency-free integration foundation.
It does not connect to external platforms or AI providers.
"""
from .contracts import (
    AuditRecord,
    OpportunitySignal,
    SocialMetricSnapshot,
    WorkflowTask,
)

__all__ = [
    "AuditRecord",
    "OpportunitySignal",
    "SocialMetricSnapshot",
    "WorkflowTask",
]
