"""python tests/run.py: a small repo with known dead and living code; the script must name exactly the dead candidates."""
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "scripts/find_candidates.py"
FILES = {
    "app.py": "import tools\n\nLIMIT_OLD = 5\n\n\ndef main():\n    tools.used()\n\n\n# def before():\n#     return tools.used()\n# before()\nmain()\n",
    "tools.py": "def used():\n    return 1\n\n\ndef forgotten():\n    return 2\n\n\ndef only_tested():\n    return 3\n",
    "leftover.py": "print('nobody starts this')\n",
    "nightly.py": "print('cron starts this')\n",
    "crontab.txt": "0 5 * * * python nightly.py\n",
    "web.js": "function drawn() { return 1; }\nfunction lost() { return 2; }\ndrawn();\n",
    "tests/test_tools.py": "import tools\n\n\ndef test_it():\n    assert tools.only_tested() == 3\n",
    ".env": "PASSWORD_NAME=x\n"}
WANTED = {("mentioned nowhere else", "app.py:3"), ("mentioned nowhere else", "tools.py:5"), ("mentioned nowhere else", "web.js:2"), ("only tests mention it", "tools.py:9"),
          ("no other file names this file", "leftover.py"), ("no other file names this file", "app.py"), ("no other file names this file", "web.js"), ("commented-out code", "app.py:10")}

with tempfile.TemporaryDirectory() as folder:
    for name, text in FILES.items():
        path = Path(folder, name)
        path.parent.mkdir(exist_ok=True)
        path.write_text(text)
    subprocess.run(["git", "init", "-q"], cwd=folder, check=True)
    subprocess.run(["git", "add", "-A", "-f"], cwd=folder, check=True)
    before = {p: p.read_bytes() for p in Path(folder).rglob("*") if p.is_file() and ".git" not in p.parts}
    out = subprocess.run([sys.executable, str(SCRIPT)], cwd=folder, capture_output=True, text=True, check=True).stdout
    got = {tuple(line.split(" | ")[:2]) for line in out.splitlines()[:-1]}
    assert got == WANTED, f"missing {WANTED - got}, too many {got - WANTED}"
    assert "PASSWORD_NAME" not in out
    assert before == {p: p.read_bytes() for p in before}, "the script changed a file"
print("ok")
