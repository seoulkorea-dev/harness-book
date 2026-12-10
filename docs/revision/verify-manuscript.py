"""Verify manuscript invariants and exercise the existing Python checks in isolated copies."""
import collections
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
BASE = "a6ac7bd5975030e541cbd296aa881fc6d3a691a5"

def need(condition, message):
    if not condition:
        raise AssertionError(message)

def run(args, cwd=ROOT, expected=0):
    p = subprocess.run(args, cwd=cwd, text=True, capture_output=True)
    need(p.returncode == expected, f"{args}: {p.returncode}\n{p.stdout}\n{p.stderr}")
    return p

def baseline(path):
    return run(["git", "show", f"{BASE}:{path}"]).stdout

# Exact, narrowly scoped F-015 correction approved within the whole-book revision.
# All other SVG content remains byte-identical to the original baseline.
APPROVED_SVG_STYLE_CHANGES = {
  "chapters/ch01.html": [
    [
      "<rect x=\"80\" y=\"320\" width=\"190\" height=\"76\" rx=\"8\" fill=\"#F8FAFC\" stroke=\"#94A3B8\" stroke-width=\"1.6\" stroke-dasharray=\"7 5\" id=\"fig-1-3-design-13\"/>",
      "<rect x=\"80\" y=\"320\" width=\"190\" height=\"76\" rx=\"8\" fill=\"#FFFFFF\" stroke=\"#78716C\" stroke-width=\"1.6\" id=\"fig-1-3-design-13\"/><path d=\"M80 354 V328 Q80 320 88 320 H262 Q270 320 270 328 V354 Z\" fill=\"#625D52\" id=\"fig-1-3-f3-header\"/>"
    ],
    [
      "<text x=\"175\" y=\"349\" font-weight=\"700\" font-family=\"Pretendard, sans-serif\" font-size=\"20\" fill=\"#2B2A26\" text-anchor=\"middle\" id=\"fig-1-3-design-14\">",
      "<text x=\"175\" y=\"345\" font-weight=\"700\" font-family=\"Pretendard, sans-serif\" font-size=\"22\" fill=\"#FFFFFF\" text-anchor=\"middle\" id=\"fig-1-3-design-14\">"
    ]
  ],
  "chapters/ch06.html": [
    [
      "<rect x=\"708\" y=\"609\" width=\"224\" height=\"64\" rx=\"10\" fill=\"#F8FAFC\" stroke=\"#94A3B8\" stroke-width=\"1.6\" stroke-dasharray=\"7 5\" id=\"fig-6-1-design-23\"/>",
      "<rect x=\"708\" y=\"609\" width=\"224\" height=\"64\" rx=\"10\" fill=\"#FFFFFF\" stroke=\"#78716C\" stroke-width=\"1.6\" id=\"fig-6-1-design-23\"/><path d=\"M708 642 V619 Q708 609 718 609 H922 Q932 609 932 619 V642 Z\" fill=\"#625D52\" id=\"fig-6-1-f3-header\"/>"
    ],
    [
      "<text id=\"fig-6-1-t32\" x=\"820.0\" y=\"634.5\" font-family=\"Pretendard, Malgun Gothic, Noto Sans CJK KR, sans-serif\" font-size=\"20\" font-weight=\"700\" fill=\"#2B2A26\" text-anchor=\"middle\">",
      "<text id=\"fig-6-1-t32\" x=\"820.0\" y=\"633\" font-family=\"Pretendard, Malgun Gothic, Noto Sans CJK KR, sans-serif\" font-size=\"22\" font-weight=\"700\" fill=\"#FFFFFF\" text-anchor=\"middle\">"
    ]
  ]
}

def expected_svg_source(old, path):
    for before, after in APPROVED_SVG_STYLE_CHANGES.get(path, []):
        need(old.count(before) == 1, f"approved SVG style baseline mismatch: {path}")
        old = old.replace(before, after)
    if path == "chapters/ch05.html":
        # F-021/F-022: use the book font for fig-5-1; only 33 exact font attributes.
        pattern = r'(<figure\b[^>]*id="fig-5-1"[^>]*>[\s\S]*?</figure>)'
        matches = re.findall(pattern, old)
        need(len(matches) == 1, "fig-5-1 baseline missing or duplicated")
        before = 'font-family="Noto Sans CJK KR"'
        after = 'font-family="Pretendard, Malgun Gothic, Noto Sans CJK KR, sans-serif"'
        need(matches[0].count(before) == 33, "fig-5-1 baseline font attribute count mismatch")
        old = old.replace(matches[0], matches[0].replace(before, after), 1)
    return old

def pre(s):
    return re.findall(r"<pre\b[^>]*>([\s\S]*?)</pre>", s)

class Scan(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.cites = [], [], []
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        for key in ("href", "src", "data-page-target"):
            if a.get(key):
                self.links.append(a[key])
        if a.get("data-ref"):
            self.cites.append(a["data-ref"])

site = json.loads((ROOT / "src/site.json").read_text())
paths = ["index.html", *[f"chapters/{x}.html" for x in ["prologue", *[f"ch{i:02}" for i in range(1,11)], "epilogue"]], "appendix/terms.html", "appendix/practice.html"]
scans = {p: Scan((ROOT / p).read_text()) for p in paths + ["appendix/references.html"]}
figures = tables = sections = 0
for p in paths:
    src = (ROOT / "src" / p).read_text()
    old = baseline("src/" + p)
    # Preserve approved code / prompt content, source figure IDs, and section identifiers.
    need(pre(src) == pre(old), f"changed pre contents: {p}")
    need(re.findall(r'<(?:h2|h3)\b[^>]*id="([^"]+)"', src) == re.findall(r'<(?:h2|h3)\b[^>]*id="([^"]+)"', old), f"changed section ID: {p}")
    need(re.findall(r'<svg\b[\s\S]*?</svg>', src) == re.findall(r'<svg\b[\s\S]*?</svg>', expected_svg_source(old, p)), f"changed SVG: {p}")
    need(Scan(src).cites == Scan(old).cites, f"changed citation keys: {p}")
    f = re.findall(r'<figure\b[^>]*id="(fig-[^"]+)"', src)
    t = re.findall(r'<figure\b[^>]*id="(tbl-[^"]+)"', src)
    need(len(set(f+t)) == len(f+t), f"duplicate figure or table ID: {p}")
    figures += len(f)
    tables += len(t)
    if re.fullmatch(r"chapters/ch\d\d.html",p):
        n = Path(p).stem
        claim = re.search(r'<p class="claim">([\s\S]*?)</p>',src)
        need(claim is not None, f"missing claim: {p}")
        claim = html.unescape(re.sub(r"<[^>]+>", "", claim[1]))
        desc = re.search(r'<meta name="description" content="([^"]*)">',(ROOT/p).read_text())
        need(claim == site["pages"][n]["desc"] == html.unescape(desc[1]), f"claim/description mismatch: {p}")
        sections += len(re.findall(r"<h2\b",src))
    print(f"INVENTORY {p}: {len(f)} numbered figures, {len(t)} numbered tables")
need(figures == 22 and tables == 66 and sections == 98, f"unexpected inventory {figures=} {tables=} {sections=}")

# Compare the entire set of local paths/anchors with the previous revision.
# Existing unresolved links are reported explicitly, not concealed or considered new passes.
def problems(scans, historical=False):
    output = set()
    for p, scan in scans.items():
        for id_, n in collections.Counter(scan.ids).items():
            if n > 1:
                output.add((p, "duplicate id", id_))
        for link in scan.links:
            url = urlsplit(link)
            if url.scheme or url.netloc or link.startswith("//"):
                continue
            target = (ROOT / p).parent / unquote(url.path) if url.path else ROOT / p
            target = target.resolve()
            if not target.is_relative_to(ROOT):
                continue
            rel = target.relative_to(ROOT).as_posix()
            if not target.exists():
                output.add((p, "missing local path", link))
            elif url.fragment and rel in scans and unquote(url.fragment) not in scans[rel].ids:
                output.add((p, "missing local anchor", link))
    return output
old_scans = {p: Scan(baseline(p)) for p in scans}
old_problems = problems(old_scans, True)
new_problems = problems(scans)
for issue in sorted(new_problems):
    print("LOCAL_REVIEW", *issue)
need(not (new_problems - old_problems), f"new local link/anchor problems: {new_problems-old_problems}")
print(f"LOCAL_LINK_REVIEW: {len(new_problems)} existing findings; 0 newly introduced")
print(f"MANUSCRIPT_INVARIANTS: {len(paths)} source pages, {sections} chapter sections, {tables} numbered tables, {figures} numbered figures, original pre/citation keys preserved; SVG exact baseline plus two F3 style corrections and fig-5-1 font correction")

# Actual baseline and controlled checker failure/restoration test, not product-driven lab completion.
source = ROOT / "examples/expense-app"
with tempfile.TemporaryDirectory() as directory:
    work = Path(directory) / "expense-practice"
    shutil.copytree(source, work)
    p = run([sys.executable, "-m", "unittest", "discover", "tests", "-q"], work)
    print("BASELINE_UNIT", p.stderr.strip())
    p = run([sys.executable, "check.py"], work, expected=1)
    expected = [
        "tests: 실행 3건, 실패 0건, 건너뜀 0건, project_code 시험 0건",
        "acceptance: 실행 5건, 실패 3건, 건너뜀 0건(정한 수 5건)",
    ]
    need(p.stdout.strip().splitlines() == expected, f"unexpected baseline output {p.stdout}")
    for row in expected:
        for page in ("chapters/ch03.html","chapters/ch07.html","appendix/practice.html"):
            need(row in (ROOT/"src"/page).read_text(), f"baseline transcript missing: {page}")
    print("BASELINE_EXIT_1:", p.stdout.strip())
    # An isolated implementation fixture for the CR-07 acceptance tests.
    # It is not a solution published for readers and is not a Claude Code session.
    def change(path, old, new):
        p = work / path
        s = p.read_text()
        need(s.count(old) == 1, f"fixture replacement: {path}")
        p.write_text(s.replace(old,new),encoding="utf-8")
    change("expense/service.py", "    errors = validate(form)\n    if errors:", 
           '    errors = validate(form)\n    code = str(form.get("project_code", "")).strip()\n    if code not in {p["code"] for p in store.load_projects(data_dir)}:\n        errors.append(f"허용되지 않은 프로젝트 코드: {code}")\n    if errors:')
    change("expense/service.py",'        "status": "요청",','        "status": "요청",\n        "project_code": code,')
    change("expense/views.py", """<td>{escape(r['purpose'])}</td><td>{escape(r['status'])}</td></tr>""",
           """<td>{escape(r['purpose'])}</td><td>{escape(r['status'])}</td><td>{escape(r.get('project_code',''))}</td></tr>""")
    change("expense/views.py","<th>사용처</th><th>상태</th></tr>","<th>사용처</th><th>상태</th><th>프로젝트 코드</th></tr>")
    change("expense/views.py",'    messages = "".join(f"<li>{escape(e)}</li>" for e in errors)',
           '''    messages = "".join(f"<li>{escape(e)}</li>" for e in errors)
    options = "".join(f'<option value="{escape(p["code"])}">{escape(p["name"])}</option>' for p in projects)''')
    change("expense/views.py",'''        "<button>등록</button></form>"''',
           '''        f'<label>프로젝트 코드 <select name="project_code">{options}</select></label>'
        "<button>등록</button></form>"''')
    change("tests/test_basic.py",'"purpose": "택시"})\n        self.assertTrue(ok, errors)', '"purpose": "택시", "project_code": "PRJ-2601"})\n        self.assertTrue(ok, errors)')
    with (work/"tests/test_basic.py").open("a",encoding="utf-8") as f:
        f.write('''\n    def test_project_code_saved(self):
        ok, errors = service.register(self.tmp, {"requester":"최하늘","date":"2026-10-06","amount":"5000","purpose":"택시","project_code":"PRJ-2602"})
        self.assertTrue(ok,errors)
        self.assertEqual(store.load_requests(self.tmp)[-1]["project_code"],"PRJ-2602")
''')
    p = run([sys.executable,"check.py"],work)
    print("FIXTURE_COMPLETE_EXIT_0:",p.stdout.strip())
    for rel in ("check.py","acceptance/test_cr07.py","data/projects.csv","data/expenses.json"):
        need((source/rel).read_bytes()==(work/rel).read_bytes(),f"protected fixture file changed: {rel}")
    copy = Path(directory)/"expense-check-practice"
    shutil.copytree(work,copy)
    target = copy/"acceptance/test_cr07.py"
    disabled = target.with_suffix(".py.disabled")
    target.rename(disabled)
    p = run([sys.executable,"check.py"],copy,expected=1)
    need("acceptance: 실행 0건" in p.stdout, "missing-test case not detected")
    print("LAB7_FIXTURE_MISSING_EXIT_1:", p.stdout.strip())
    disabled.rename(target)
    p = run([sys.executable,"check.py"],copy)
    print("LAB7_FIXTURE_RESTORED_EXIT_0:",p.stdout.strip())
    # Lab 8 command-level check in a local temporary Git repository.
    run(["git","init","-q"],work)
    run(["git","config","user.name","Review Fixture"],work)
    run(["git","config","user.email","review@example.invalid"],work)
    run(["git","add","-A"],work)
    run(["git","commit","-qm","review fixture"],work)
    before = run(["git","rev-parse","HEAD"],work).stdout
    for args in (["status","--short"],["diff","--stat"],["diff","--cached","--stat"]):
        need(not run(["git",*args],work).stdout.strip(),f"unexpected fixture state: {args}")
    need(before == run(["git","rev-parse","HEAD"],work).stdout,"HEAD changed during read-only review")
    print("LAB8_READ_ONLY_COMMANDS: verified in local fixture; no external service contacted")
print("SCOPE: model/product-driven labs 2–6 and complete lab 7/8 workflow remain unverified; fixture checks are not substitutes.")
