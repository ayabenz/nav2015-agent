import pytest

from scripts.workflows.summarize_hardened_timings import summarize


def job(name, start, end, *, status="completed", conclusion="success"):
    return {"name": name, "started_at": start, "completed_at": end,
            "status": status, "conclusion": conclusion}


def test_parallel_workers_report_wall_time_and_runner_time_separately():
    jobs = [job("worker(shard 1)", "2026-12-14T00:00:00Z", "2026-12-14T00:01:00Z"),
            job("worker(shard 2)", "2026-12-14T00:00:00Z", "2026-12-14T00:02:00Z")]
    result = summarize(jobs)
    assert result["phases"]["workers"] == {
        "count": 2, "max_seconds": 120.0, "sum_runner_seconds": 180.0}
    assert result["observed_job_span_seconds"] == 120.0
    assert result["job_span_is_not_workflow_elapsed"] is True
    assert result["end_to_end_10x_verified"] is False
    assert result["output_equivalence_verified"] is False


def test_incomplete_job_prevents_success_claim():
    result = summarize([job("worker(shard 1)", None, None,
                            status="in_progress", conclusion=None)])
    assert result["all_jobs_successful"] is False
    assert result["observed_job_span_seconds"] is None
    assert result["unverified_jobs"] == ["worker(shard 1)"]


def test_missing_or_negative_timing_fails_closed():
    with pytest.raises(ValueError):
        summarize([])
    with pytest.raises(ValueError):
        summarize([job("prepare", None, None)])
    with pytest.raises(ValueError):
        summarize([job("prepare", "2026-12-14T00:02:00Z", "2026-12-14T00:01:00Z")])


def test_timezone_naive_timestamps_are_rejected():
    with pytest.raises(ValueError, match="timezone"):
        summarize([job("prepare", "2026-12-14T00:00:00", "2026-12-14T00:01:00")])


def test_offset_aware_timestamps_normalize_to_same_duration():
    result = summarize([job("prepare", "2026-12-14T07:00:00+07:00",
                            "2026-12-14T00:01:00Z")])
    assert result["observed_job_span_seconds"] == 60.0
