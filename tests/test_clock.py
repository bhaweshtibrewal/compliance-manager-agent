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


# --- hard inputs and the table ----------------------------------------------------------------------------
def _run(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = ck.main([*args, "--profile", ""])
    return code, buf.getvalue()


START = ("--start", "2026/03/04 14:05", "--tz", "Europe/London")


def test_a_target_that_is_not_a_share_is_refused():
    for t in ("50", "0", "-1", "1.01", "nan"):
        code, out = _run("72h", *START, f"--target={t}")
        assert code == 2 and "NOTHING CALCULATED" in out and "deadline" not in out, (t, out)
    assert _run("72h", *START, "--target", "1")[0] == 0


def test_unclear_start_and_zone_give_one_line_and_no_traceback():
    for start in ("31/01/2026 10:00", "2026/01/31 2:05 PM", "2026/01/31", "2026/13/01 10:00", "", "yesterday"):
        code, out = _run("72h", "--start", start)
        assert code == 2 and "24-hour" in out and out.count("\n") == 1, (start, out)
    for tz in ("IST", "Mars/Base", "", "../etc"):
        code, out = _run("72h", "--start", "2026/01/31 10:00", "--tz", tz)
        assert (code == 2 and "Europe/London" in out) or tz == "IST" and code == 0, (tz, out)


def test_a_bad_target_in_the_profile_is_refused_too():
    def body(tmp):
        import os
        os.makedirs(".crew")
        with open(".crew/profile.md", "w") as fh:
            fh.write("internal_target: 50\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert ck.main(["72h", *START]) == 2
    _in_temp_dir(body)


def test_breach_in_the_eu_and_india_earliest_first():
    code, out = _run("--event", "breach", "--regimes", "EU, in", *START)
    assert code == 1
    assert out.index("IN  6h  deadline Wed 04 Mar 2026 20:05 GMT") < out.index("EU  72h  deadline Sat 07 Mar 2026 14:05 GMT") < out.index("no fixed time")


def test_business_days_skip_the_weekend():
    code, out = _run("--event", "optout", "--regimes", "ca", *START)
    assert code == 0 and "deadline Wed 25 Mar 2026" in out


def test_a_place_or_event_that_is_not_there_is_never_silence():
    assert _run("--event", "breach", "--regimes", "br", *START)[0] == 2
    assert _run("--event", "fire", "--regimes", "eu", *START)[0] == 2
    assert _run("--event", "breach", *START)[0] == 2 and _run(*START)[0] == 2
    code, out = _run("--event", "access", "--regimes", "au", *START)
    assert code == 1 and "NOT IN THE TABLE" in out


def test_what_was_not_read_at_the_source_says_so():
    for r, e in ck.RULES:
        for what, dur, rule, link, seen in ck.RULES[(r, e)]:
            assert ("NOT READ AT THE SOURCE" in _run("--event", e, "--regimes", r, *START)[1]) or seen
            assert link.startswith("https://") and rule


def test_the_reference_table_has_every_rule():
    text = (ROOT / "skills/compliance-manager-agent/references/clock-table.md").read_text()
    for rows in ck.RULES.values():
        for what, dur, rule, link, seen in rows:
            assert link in text, link


def test_worked_example_shows_what_the_script_prints():
    text = (ROOT / "skills/compliance-manager-agent/references/worked-example.md").read_text()
    assert _run("--event", "breach", "--regimes", "eu,in,ca", *START)[1].strip() in text


def test_a_start_with_its_own_offset_is_still_shown_in_the_zone_you_gave():
    code, out = _run("72h", "--start", "2026/03/04 14:05+00:00", "--tz", "Asia/Kolkata")
    assert code == 0 and "deadline Sat 07 Mar 2026 14:05 UTC | Sat 07 Mar 2026 19:35 IST" in out, out
    same = _run("30d", *START)[1]  # the clocks change in between: the zone decides, not the offset
    assert _run("30d", "--start", "2026/03/04 14:05+00:00", "--tz", "Europe/London")[1] == same
    code, out = _run("72h", "--start", "2026/03/04 14:05+00:00", "--tz", "Nowhere/Bad")
    assert code == 2 and "Europe/London" in out, out
    assert "14:05 UTC+05:30" in _run("72h", "--start", "2026/03/04 14:05+05:30")[1]  # no zone given: as you wrote it


def _with_profile(raw, *args):
    import os, tempfile
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "profile.md")
        with open(p, "wb") as fh:
            fh.write(raw)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ck.main([*args, "--profile", p])
        return code, buf.getvalue()


def test_a_target_in_the_profile_that_is_not_a_number_is_said():
    for bad in ("25%", "0,25", "half"):
        code, out = _with_profile(f"internal_target: {bad}\n".encode(), "4d", *START)
        assert code == 2 and "NOTHING CALCULATED" in out and bad in out, (bad, out)
    assert "internal target Thu 05 Mar" in _with_profile(b"internal_target: 0.25\n", "4d", *START)[1]
    assert _with_profile(b"internal_target: 25%\n", "4d", *START, "--target", "0.5")[0] == 0


def test_a_profile_saved_by_a_windows_editor_is_read_or_refused():
    args = ("4d", "--start", "2026/07/04 00:00")
    assert "CEST" in _with_profile(b"\xef\xbb\xbftimezone: Europe/Berlin\n", *args)[1]
    code, out = _with_profile("timezone: Europe/Berlin\n".encode("utf-16"), *args)
    assert code == 2 and "UTF-8" in out, out
