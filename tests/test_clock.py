import contextlib
import importlib.util
import io
import pathlib
from datetime import timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("clock", ROOT / "skills/compliance-manager-agent/scripts/clock.py")
ck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ck)


def test_72_hours_in_utc():
    s = ck.parse_start("2026/03/04 14:05", "UTC")
    e = ck.deadline(s, "72h")
    assert (e.day, e.hour, e.minute) == (7, 14, 5)


def test_hours_cross_a_clock_change_in_real_time():
    s = ck.parse_start("2026/03/28 12:00", "Europe/London")
    e = ck.deadline(s, "24h")
    assert (e.astimezone(timezone.utc) - s.astimezone(timezone.utc)).total_seconds() == 86400
    assert e.hour == 13  # clocks went forward overnight


def test_month_end_clamps():
    s = ck.parse_start("2026/01/31 09:00", "UTC")
    e = ck.deadline(s, "1m")
    assert (e.month, e.day) == (2, 28)


def test_internal_target_is_half_way():
    s = ck.parse_start("2026/03/04 00:00", "UTC")
    e = ck.deadline(s, "4d")
    assert ck.target(s, e, 0.5).day == 6


def test_bad_duration_raises():
    try:
        ck.deadline(ck.parse_start("2026/03/04 00:00", "UTC"), "3 days")
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_main_prints_each_deadline():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert ck.main(["--start", "2026/03/04 14:05", "--tz", "Asia/Kolkata", "72h", "30d"]) == 0
    out = buf.getvalue()
    assert "72h" in out and "30d" in out and "internal target" in out



# --- crew profile (.crew/) -------------------------------------------------------------------------------
def _load_fresh(rel, name):
    import importlib.util as _iu
    import pathlib as _pl
    root = _pl.Path(__file__).resolve().parents[1]
    sp = _iu.spec_from_file_location(name + "_profile_test", root / rel)
    mod = _iu.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod


def _in_temp_dir(fn):
    import os as _os
    import tempfile as _tf
    old = _os.getcwd()
    with _tf.TemporaryDirectory() as tmp:
        _os.chdir(tmp)
        try:
            return fn(tmp)
        finally:
            _os.chdir(old)

REL = "skills/compliance-manager-agent/scripts/clock.py"


def test_runs_with_no_crew_folder_and_reads_profile():
    import contextlib, io, os
    mod = _load_fresh(REL, "clock")
    def body(tmp):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert mod.main(["72h", "--start", "2026/03/04 14:05"]) == 0
        assert "UTC" in out.getvalue()
        os.makedirs(".crew")
        with open(".crew/compliance-manager-agent.md", "w") as fh:
            fh.write("timezone: Europe/Berlin\ninternal_target: 0.25\n")
        out2 = io.StringIO()
        with contextlib.redirect_stdout(out2):
            assert mod.main(["72h", "--start", "2026/03/04 14:05"]) == 0
        assert out2.getvalue() != out.getvalue(), "the profile time zone must change the local times"
    _in_temp_dir(body)
