"""Lists what might be dead: names and files that no other place mentions, names only tests mention, commented-out code.
    python find_candidates.py [folder]     run inside a git repo. Reads only; candidates, never proof."""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

SECRET = re.compile(r"(^|/)(\.env|id_|credentials|secrets?|kubeconfig|\.npmrc|\.pypirc|\.netrc|\.git-credentials|profiles\.yml|settings[^/]*\.json)|\.(pem|key|p12|pfx|jks|keystore|tfvars|tfstate)", re.I)
SKIP = re.compile(r"(^|/)(node_modules|vendor|dist|build|migrations|__pycache__)/|\.min\.|\.lock$|-lock\.")
DEFINED = {
    ".py": r"^[ \t]*(?:async[ \t]+)?(?:def|class)[ \t]+(\w+)|^([A-Z][A-Z0-9_]{2,})[ \t]*(?::[^=\n]+)?=",
    ".js": r"^[ \t]*(?:export[ \t]+)?(?:default[ \t]+)?(?:async[ \t]+)?(?:function\*?|class)[ \t]+(\w+)|^(?:export[ \t]+)?(?:const|let|var)[ \t]+(\w+)[ \t]*=",
    ".sql": r"(?i)\bcreate[ \t]+(?:or[ \t]+replace[ \t]+)?(?:temp(?:orary)?[ \t]+)?(?:macro|function|procedure|view|table)[ \t]+(?:if[ \t]+not[ \t]+exists[ \t]+)?(?:\w+\.)*(\w+)"}
DEFINED |= {e: DEFINED[".js"] for e in (".ts", ".tsx", ".jsx", ".mjs")}
OLD_CODE = {".py": r"^\s*#\s*(?:(?:def|class|return|import|from|if|for|while)\b.*[:()]|\w+(?:\.\w+)*\(.*\)\s*$|\w+\s*=\s*\S+)",
            ".js": r"^\s*//\s*(?:.*[;{}]\s*$|(?:const|let|var|return|import|function)\b)", ".sql": r"(?i)^\s*--\s*(?:select|insert|update|delete|create|drop|join|where)\b.*"}
OLD_CODE |= {e: OLD_CODE[".js"] for e in (".ts", ".tsx", ".jsx", ".mjs")}
NAMELESS = {"__init__", "__main__", "index", "main", "conftest", "setup", "README", "LICENSE"}


def is_test(path):
    return bool(re.search(r"(^|/)(tests?|__tests__|spec)/|(^|/)test_|[._](test|spec)\.", path))


def texts():
    """{path: text} of every tracked text file that may be opened"""
    out = {}
    for path in subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True, check=True).stdout.split("\0"):
        if path and not SECRET.search(path) and not SKIP.search(path) and Path(path).is_file() and Path(path).stat().st_size < 2_000_000:
            try:
                out[path] = Path(path).read_text(encoding="utf-8")
            except UnicodeDecodeError:
                pass
    return out


def main(folder=""):
    files = texts()
    words = {p: Counter(re.findall(r"\w+", t)) for p, t in files.items()}
    everywhere, in_tests = Counter(), Counter()
    for path, count in words.items():
        everywhere.update(count)
        if is_test(path):
            in_tests.update(count)
    asked = [p for p in files if not folder or p == folder or p.startswith(folder.rstrip("/") + "/")]
    found = []
    for path in asked:
        end, text = Path(path).suffix, files[path]
        for m in re.finditer(DEFINED.get(end, r"(?!)"), text, re.M):
            name = next(g for g in m.groups() if g)
            line = text.count("\n", 0, m.start(m.lastindex)) + 1
            if name.startswith("__") or is_test(path) and re.match(r"(?i)test|pytest_|setup|teardown", name):
                continue
            if everywhere[name] == 1:
                found.append(("mentioned nowhere else", f"{path}:{line}", name))
            elif not is_test(path) and everywhere[name] - in_tests[name] == 1:
                found.append(("only tests mention it", f"{path}:{line}", name))
        stem = Path(path).stem
        if (end in DEFINED or end == ".sh") and not is_test(path) and stem not in NAMELESS and not any(stem in t for p, t in files.items() if p != path):
            found.append(("no other file names this file", path, stem))
        block = 0
        for n, row in enumerate([*text.splitlines(), ""], 1):
            if end in OLD_CODE and re.match(OLD_CODE[end], row):
                block += 1
            else:
                if block >= 2:
                    found.append(("commented-out code", f"{path}:{n - block}", f"{block} lines"))
                block = 0
    for kind, place, what in sorted(found):
        print(f"{kind} | {place} | {what}")
    print(f"{len(found)} candidates in {len(asked)} files. No proof yet: names can be built at run time or used from outside.")


if __name__ == "__main__":
    main(*sys.argv[1:2])
