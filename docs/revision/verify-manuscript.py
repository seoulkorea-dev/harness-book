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

# Exact semantic corrections for fig-3-1 and fig-6-1; only the listed SVG changes are accepted.
# Do not reset the reference baseline or skip the SVG comparison.
REVIEW_SVG_SEMANTIC_CHANGES = {
  "chapters/ch03.html": [
    [
      "작업 단위별 통과 값 변경</text>",
      "작업 단위별 통과 값 변경 조건</text>"
    ],
    [
      "커밋 확인 뒤</text>",
      "커밋 성공 확인 후</text>"
    ],
    [
      ">검토 보고</text><text x=\"480\" y=\"623\"",
      ">공통 검토 및 승인</text><text x=\"480\" y=\"623\""
    ],
    [
      "커밋 승인 + 완료 판정 → 다음 작업</text>",
      "검토 보고, 커밋 승인 (작업별 시점 적용)</text>"
    ],
    [
      "<path d=\"M480 516 L480 558\" fill=\"none\" stroke=\"#0284c7\" stroke-width=\"2.5\" stroke-linecap=\"round\" stroke-linejoin=\"round\" marker-end=\"url(#fig-3-1-b)\" id=\"fig-3-1-design-23\"/>",
      ""
    ],
    [
      "작업 2는 승인자가 commit 확인 뒤 true, 작업 3과 4는 검사 기준 충족 시 구현 에이전트가 true, 작업 5는 시나리오 승인 후 승인자가 true로 변경한다. 검토 보고와 commit 승인 후 다음 작업으로 진행하며",
      "작업 2는 승인자가 commit 성공 확인 후 true, 작업 3과 4는 검사 기준 충족 시 구현 에이전트가 true, 작업 5는 시나리오 승인 후 승인자가 true로 변경한다. 공통 검토 및 승인은 각 작업의 조건에 맞는 시점에 적용하며"
    ]
  ],
  "chapters/ch06.html": [
    [
      "미통과 첫 단위를 선택하고, 확인 결과에 따라 반복 또는 중단</text>",
      "미통과 단위를 선택하고, 확인 결과에 따라 반복 또는 종료</text>"
    ],
    [
      "통과 값 false</text>",
      "통과 값 false 확인</text>"
    ],
    [
      "첫 단위</text>",
      "목록 조회</text>"
    ],
    [
      "<path class=\"flow-edge\" d=\"M618 206 L618 248\" fill=\"none\" stroke=\"#0284c7\" stroke-width=\"2.5\" stroke-linejoin=\"round\" marker-end=\"url(#fig-6-1-b)\" id=\"fig-6-1-design-15\"/>",
      "<path class=\"flow-edge\" d=\"M618 206 L618 248\" fill=\"none\" stroke=\"#0284c7\" stroke-width=\"2.5\" stroke-linejoin=\"round\" marker-end=\"url(#fig-6-1-b)\" id=\"fig-6-1-design-15\"/><rect id=\"fig-6-1-complete\" x=\"794\" y=\"140\" width=\"138\" height=\"66\" rx=\"10\" fill=\"#FFFFFF\" stroke=\"#78716C\" stroke-width=\"1.6\"/><text id=\"fig-6-1-complete-t1\" x=\"863\" y=\"166.5\" font-family=\"Pretendard, Malgun Gothic, Noto Sans CJK KR, sans-serif\" font-size=\"20\" font-weight=\"700\" fill=\"#2B2A26\" text-anchor=\"middle\">전체 완료</text><text id=\"fig-6-1-complete-t2\" x=\"863\" y=\"193.5\" font-family=\"Pretendard, Malgun Gothic, Noto Sans CJK KR, sans-serif\" font-size=\"20\" font-weight=\"400\" fill=\"#625D52\" text-anchor=\"middle\">종료</text><path id=\"fig-6-1-complete-edge\" class=\"flow-edge\" d=\"M764 173 L794 173\" fill=\"none\" stroke=\"#0284c7\" stroke-width=\"2.5\" stroke-linejoin=\"round\" marker-end=\"url(#fig-6-1-b)\"/><text id=\"fig-6-1-complete-label\" x=\"779\" y=\"132\" font-family=\"Pretendard, Malgun Gothic, Noto Sans CJK KR, sans-serif\" font-size=\"20\" font-weight=\"700\" fill=\"#0284c7\" text-anchor=\"middle\">없음</text><text id=\"fig-6-1-continue-label\" x=\"655\" y=\"234\" font-family=\"Pretendard, Malgun Gothic, Noto Sans CJK KR, sans-serif\" font-size=\"20\" font-weight=\"700\" fill=\"#0284c7\" text-anchor=\"middle\">있음</text>"
    ],
    [
      "오른쪽 첫 미통과 단위를 선택해 수행하고 기준을 확인한다.",
      "오른쪽 첫 미통과 단위를 찾고, 없으면 전체 완료로 종료하며, 있으면 수행하고 기준을 확인한다."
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
    for before, after in REVIEW_SVG_SEMANTIC_CHANGES.get(path, []):
        # aria-label is present on the wrapper and SVG, other edits are unique.
        expected_count = 2 if before.startswith(("작업 2는 승인자가", "오른쪽 첫 미통과")) else 1
        need(old.count(before) == expected_count, f"semantic SVG baseline mismatch: {path}: {before[:40]}")
        old = old.replace(before, after)
    return old

def pre(s):
    return re.findall(r"<pre\b[^>]*>([\s\S]*?)</pre>", s)

# Exact date-only revisions authorized for the fictional examples in chapters 4 and 8.
# Keep the original baseline and reject any other code or prompt changes.
APPROVED_EXAMPLE_DATE_CHANGES = {
  "chapters/ch04.html": [
    [
      "2026-10-12 운영 위원회에서 아래 변경 요청 사항의 수용 여부를 결정해야 해.",
      "운영 위원회에서 아래 변경 요청 사항의 수용 여부를 결정해야 해."
    ],
    [
      "요청 부서: 재무팀, 요청일: 2026-10-05",
      "요청 부서: 재무팀"
    ]
  ],
  "chapters/ch08.html": [
    [
      "| 번호 | 날짜 | 결정 | 대체 | 이유 |",
      "| 번호 | 시점 | 결정 | 대체 | 이유 |"
    ],
    [
      "| D-012 | 2026-10-12 |",
      "| D-012 | 최초 결정 |"
    ],
    [
      "| D-015 | 2026-10-16 |",
      "| D-015 | 후속 결정 |"
    ]
  ]
}

def expected_pre_contents(old, path):
    blocks = pre(old)
    for before, after in APPROVED_EXAMPLE_DATE_CHANGES.get(path, []):
        need(sum(block.count(before) for block in blocks) == 1, f"example date baseline mismatch: {path}")
        blocks = [block.replace(before, after) for block in blocks]
    if path == "appendix/practice.html":
        old_setup = 'git clone https://github.com/seoulkorea-dev/harness-book.git\ncp -r harness-book/examples/expense-app expense-practice\ncd expense-practice\ngit init\ngit add -A\ngit commit -m "실습 시작 상태"'
        need(blocks.count(old_setup) == 1, "old setup block mismatch")
        i = blocks.index(old_setup)
        blocks[i:i+1] = ['mkdir expense-practice\ncd expense-practice\nmkdir -p expense tests acceptance data docs reference', 'git init\ngit add -A\ngit commit -m "실습 시작 상태"']
        for rel in PRACTICE_FILES:
            blocks.append("<code>" + html.escape(practice_source(rel).rstrip(), quote=False) + "</code>")
    return blocks

PRACTICE_FILES = [".gitignore","DECISIONS.md","docs/CR.md","data/expenses.json","data/projects.csv","expense/__init__.py","expense/store.py","expense/service.py","expense/views.py","app.py","tests/test_basic.py","acceptance/test_cr07.py","check.py","reference/CLAUDE.example.md","reference/reviewer.example.md","reference/settings.example.json","reference/tasks.example.json","harness_loop.py","review-templates.md"]

def practice_source(rel):
    folder = "revision-labs" if rel in PRACTICE_FILES[-2:] else "expense-app"
    return (ROOT / "examples" / folder / rel).read_text(encoding="utf-8")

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
    need(pre(src) == expected_pre_contents(old, p), f"changed pre contents: {p}")
    source_section_ids = re.findall(r'<(?:h2|h3)\b[^>]*id="([^"]+)"', src)
    baseline_section_ids = re.findall(r'<(?:h2|h3)\b[^>]*id="([^"]+)"', old)
    if p == "chapters/ch03.html":
        # Author-requested reading-order revision: only this exact heading move and one subsection are allowed.
        need(baseline_section_ids == ["design-overview","example","specification","spec","purpose","input","stop","approval","files","work-design","work-units","acceptance-design","criteria","completed-spec","implementation","permission-details","settings-example","reviewer-example","check","verification-limits","practical-design","revision-application","publishing-design","harness-improvement","principle"], "ch03 baseline heading IDs changed")
        need(source_section_ids == ["design-overview","example","specification","spec","purpose","input","stop","approval","work-design","work-units","acceptance-design","criteria","unit-completion","files","completed-spec","implementation","permission-details","settings-example","reviewer-example","check","verification-limits","practical-design","revision-application","publishing-design","harness-improvement","principle"], "ch03 approved heading sequence changed")
    elif p == "appendix/practice.html":
        ids = ["practice-files"] + ["file-" + re.sub(r"[^a-zA-Z0-9]+", "-", rel).strip("-").lower() for rel in PRACTICE_FILES]
        i = baseline_section_ids.index("trouble")
        need(source_section_ids == baseline_section_ids[:i] + ids + baseline_section_ids[i:], "practice file headings mismatch")
    else:
        need(source_section_ids == baseline_section_ids, f"changed section ID: {p}")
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
print(f"MANUSCRIPT_INVARIANTS: {len(paths)} source pages, {sections} chapter sections, {tables} numbered tables, {figures} numbered figures, original pre contents except exact authorized fictional-date edits, citation keys preserved; SVG exact baseline plus prior style/font corrections and two scoped semantic corrections")

# Actual baseline and controlled checker failure/restoration test, not product-driven lab completion.
source = ROOT / "examples/expense-app"
with tempfile.TemporaryDirectory() as directory:
    work = Path(directory) / "expense-practice"
    work.mkdir()
    printed = (ROOT / "src/appendix/practice.html").read_text(encoding="utf-8")
    embedded = re.findall(r'<h3 id="file-[^"]+">([^<]+)</h3>\s*<pre><code>([\s\S]*?)</code></pre>', printed)
    need([rel for rel, _ in embedded] == PRACTICE_FILES, "embedded file list mismatch")
    for rel, body in embedded:
        code = html.unescape(body)
        need(code == practice_source(rel).rstrip(), f"embedded source mismatch: {rel}")
        target = (Path(directory) if rel in PRACTICE_FILES[-2:] else work) / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(code + "\n", encoding="utf-8")
    print(run([sys.executable, str(Path(directory) / "harness_loop.py")], Path(directory)).stdout.strip())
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
