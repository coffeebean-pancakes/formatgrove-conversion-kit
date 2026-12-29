"""Run with Python 3.9+ and Node 18+. All records are fictional."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
from formatgrove_quality import validate_csv

os.chdir(ROOT)
rules = "examples/inventory.json"
tests = [
    ("required", "ok", " ", ""), ("unique", "001", " 001", ""),
    ("integer", "-2", "2.1", ""), ("number", "-.5", "NaN", ""),
    ("range", "10", "11", "0,10"), ("length", "🐝", "ab", "1,1"),
    ("date", "2024-02-29", "2025-02-29", ""),
    ("email", "x@example.org", "x@", ""), ("trim", "a", " a ", ""),
    ("oneOf", "a", "A", "a,b")
]
with TemporaryDirectory() as tmp:
    folder = Path(tmp)
    data, profile = folder / "input.csv", folder / "rules.json"
    for kind, good, bad, arg in tests:
        text = f"\ufeffID,Comment\r\n{good},\"tea, blue\"\r\n{bad},\"two\r\nlines\"\r\n"
        p = dict(name="Test", version=1, rules=[dict(column="ID", type=kind, arg=arg)])
        profile.write_text(json.dumps(p))
        data.write_bytes(text.encode())
        py = validate_csv(text, p)
        js = subprocess.run(["node", "js/cli.cjs", data, profile], capture_output=True)
        assert js.returncode == 1 and json.loads(js.stdout) == py, kind
        assert py["details"] == [[1, 3]]
    for name, code in [("inventory", 0), ("issues", 1)]:
        args = [f"examples/{name}.csv", rules]
        js = subprocess.run(["node", "js/cli.cjs", *args], capture_output=True)
        py = subprocess.run([sys.executable, "-m", "formatgrove_quality", *args],
                            cwd=ROOT, env=dict(os.environ, PYTHONPATH=str(ROOT / "python")), capture_output=True)
        assert py.returncode == js.returncode == code and json.loads(js.stdout) == json.loads(py.stdout)
    for sample in ["x,y\n1,2", "sku,sku,quantity\n1,2,3", "x,y\n1"]:
        data.write_text(sample)
        for cmd in [["node", "js/cli.cjs"], [sys.executable, "-m", "formatgrove_quality"]]:
            result = subprocess.run(cmd+[data, rules], capture_output=True, env=dict(os.environ, PYTHONPATH="python"))
            assert result.returncode == 2
    missing = folder / "missing.csv"
    missing.write_text("id\nsecret-marker")
    for name, strict, code, status in [
        ("inventory", "true", 0, "Passed"), ("issues", "true", 1, "Failed"),
        ("issues", "false", 0, "Failed"), ("missing", "false", 1, "Blocked"),
        ("../unavailable", "false", 1, None)
    ]:
        output = folder / "result"
        output.write_text("")
        env = dict(os.environ, GITHUB_WORKSPACE=str(folder), GITHUB_OUTPUT=str(output),
                   GITHUB_STEP_SUMMARY=str(folder / "summary"), INPUT_DATA=name+".csv",
                   INPUT_RULES="inventory.json")
        for path in Path("examples").glob("*"):
            (folder / path.name).write_bytes(path.read_bytes())
        env["INPUT_FAIL-ON-ISSUES"] = strict
        action = subprocess.run(["node", "action.cjs"], env=env, capture_output=True)
        assert action.returncode == code, action.stderr
        if status:
            assert "status="+status in output.read_text()
        assert b"secret-marker" not in action.stdout+action.stderr
print("Passed 10 rule comparisons, CLI parity, blocked and malformed tables, and 5 Action scenarios.")
