"""Unit tests for the public AVARE MEDIA AI shared contracts."""
import unittest

from avare_core import (
    AuditRecord,
    OpportunitySignal,
    SocialMetricSnapshot,
    WorkflowTask,
)

UTC = "2026-12-13T12:00:00Z"


class OpportunitySignalTests(unittest.TestCase):
    def test_valid_signal_serializes(self):
        signal = OpportunitySignal(
            signal_id="oip:signal-001",
            source="github",
            title="Rising developer interest",
            observed_at=UTC,
            score=82.5,
            attributes={"language": "python", "count": 12},
        )
        data = signal.to_dict()
        self.assertEqual(data["schema_version"], "1.0")
        self.assertEqual(data["score"], 82.5)

    def test_rejects_score_out_of_range(self):
        with self.assertRaises(ValueError):
            OpportunitySignal("s1", "source", "title", UTC, score=101)

    def test_rejects_timezone_naive_timestamp(self):
        with self.assertRaises(ValueError):
            OpportunitySignal("s1", "source", "title", "2026-12-13T12:00:00")


class SocialMetricSnapshotTests(unittest.TestCase):
    def test_valid_manual_metrics_preserve_provenance(self):
        snapshot = SocialMetricSnapshot(
            account_id="account-1",
            platform="youtube",
            captured_at=UTC,
            metrics={"views": 1000, "likes": 45},
            data_origin="manual",
        )
        self.assertEqual(snapshot.to_dict()["data_origin"], "manual")

    def test_rejects_negative_metric(self):
        with self.assertRaises(ValueError):
            SocialMetricSnapshot(
                "account-1", "youtube", UTC, {"views": -1}, "api"
            )

    def test_rejects_unknown_data_origin(self):
        with self.assertRaises(ValueError):
            SocialMetricSnapshot(
                "account-1", "youtube", UTC, {"views": 10}, "guessed"
            )


class WorkflowTaskTests(unittest.TestCase):
    def test_queued_task_can_require_approval(self):
        task = WorkflowTask(
            task_id="task-1",
            module="automation",
            action="prepare_post",
            status="queued",
            created_at=UTC,
            approval_required=True,
        )
        self.assertTrue(task.approval_required)

    def test_execution_requires_named_human_approval(self):
        with self.assertRaises(ValueError):
            WorkflowTask(
                task_id="task-2",
                module="automation",
                action="publish_post",
                status="running",
                created_at=UTC,
                approval_required=True,
            )

    def test_approved_execution_has_approver(self):
        task = WorkflowTask(
            task_id="task-3",
            module="automation",
            action="publish_post",
            status="running",
            created_at=UTC,
            approval_required=True,
            approved_by="human-reviewer",
        )
        self.assertEqual(task.approved_by, "human-reviewer")


class AuditRecordTests(unittest.TestCase):
    def test_valid_audit_record(self):
        record = AuditRecord(
            event_id="audit-1",
            actor="human-reviewer",
            action="approve",
            target_id="task-3",
            occurred_at=UTC,
            outcome="success",
            details={"reason": "reviewed"},
        )
        self.assertEqual(record.to_dict()["outcome"], "success")

    def test_rejects_invalid_outcome(self):
        with self.assertRaises(ValueError):
            AuditRecord(
                "audit-2", "system", "execute", "task-4",
                UTC, "unknown",
            )


if __name__ == "__main__":
    unittest.main()
