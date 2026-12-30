"""Fill the Words exercise in practice/index.html with the lesson vocabulary.

Run after adding a lesson:  python -I _build/build_practice.py
It reads the VOCAB list from every build*.py (without running the page build)
and writes it between the /*WORDS*/ and /*END*/ markers in practice/index.html.
Append-only: existing words keep their position (ids w0, w1… are positional and her progress depends on them).
"""
import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "practice" / "index.html"


def vocab_from(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    out = []
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AugAssign)):
            t = node.targets[0] if isinstance(node, ast.Assign) else node.target
            name = t.attr if isinstance(t, ast.Attribute) else getattr(t, "id", "")
            if name == "VOCAB":
                if isinstance(node, ast.Assign):
                    out = []
                out += ast.literal_eval(node.value)
    return out


src = APP.read_text(encoding="utf-8")
old = json.loads(re.search(r"/\*WORDS\*/(.*?)/\*END\*/", src, re.S).group(1))
words, seen = list(old), {w[6] for w in old}
files = [ROOT / "_build" / "build_demo.py"] + sorted((ROOT / "_build").glob("build_l*.py"))
for f in files:
    for v in vocab_from(f):
        key, word, _ipa, pos, _lvl, definition = v[:6]
        if key in seen:
            continue
        seen.add(key)
        words.append([word, pos, definition, "", "", "phrases", key])  # English only

new = re.sub(r"/\*WORDS\*/.*?/\*END\*/",
             lambda m: "/*WORDS*/" + json.dumps(words, ensure_ascii=False) + "/*END*/", src, count=1, flags=re.S)
APP.write_text(new, encoding="utf-8", newline="\n")
print(f"{len(words)} words ({len(words) - len(old)} new) written to {APP}")
