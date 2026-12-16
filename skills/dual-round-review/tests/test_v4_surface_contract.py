"""dual-round-review V4.0 表面契约、体积预算、退役防回流与可移植性测试。"""
from __future__ import annotations

import re
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None

SKILL_DIR = Path(__file__).resolve().parents[1]

FRONTMATTER_RX = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL)
UNQUOTED_COLON_SPACE_RX = re.compile(r":(?:\s|$)")
FENCE_RX = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE_RX = re.compile(r"`[^`]*`")
MD_LINK_RX = re.compile(r"\]\(([^)]+)\)")
CROSS_SKILL_RX = re.compile(
    r"(?:^|[\s(=/\"\'>、，（])(?:[^)\s\"\'<>]*?[\\/])*(?<![.])"
    r"(?:taste-driven-designer|goal-loop|frontend-qa-gate|doc-governance|clarification-protocol)[\\/]",
    re.IGNORECASE,
)

RETIRED_V3_PATHS = (
    "scripts",
    "templates",
    "scripts/check-review-report.py",
    "scripts/check-review-report.sh",
    "scripts/prepare-review-context.py",
    "scripts/prepare-review-context.sh",
    "templates/review-archive-index.md",
    "templates/r1-report-code.md",
    "templates/r2-report.md",
    "tests/test_check_review_report.py",
    "tests/test_prepare_review_context.py",
    "tests/test_v3_surface_contract.py",
)

RETIRED_BUREAUCRACY_TOKENS = (
    "REPORT_SHA256",
    "prepare-review-context",
    "check-review-report",
    "路径预授权",
    "transcribed",
    "上下游 5~10 行",
    "Artifact Review",
)

PERSONAL_PATH_PATTERNS = (
    re.compile(r"/home/[A-Za-z0-9_.-]+"),
    re.compile(r"/Users/[A-Za-z0-9_.-]+"),
    re.compile(r"[A-Za-z]:\\"),
)

PRIVATE_REPO_TOKENS = (
    "docs/project/plans/",
    "RFC-0001",
)

VENDOR_MODEL_RX = re.compile(r"\b(?:Gemini|DeepSeek|Claude|GPT-)", re.IGNORECASE)


def _fallback_parse_frontmatter(body: str) -> dict[str, str]:
    """纯标准库 YAML frontmatter 解析器，拦截未加引号的 ': ' 陷阱。"""
    meta: dict[str, str] = {}
    lines = body.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip() or ln.lstrip().startswith("#"):
            i += 1
            continue
        key, sep, raw = ln.partition(":")
        assert sep, f"非法 YAML 行: {ln!r}"
        val = raw.strip()
        if val in (">", "|", ">-", "|-"):
            blk: list[str] = []
            i += 1
            while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                blk.append(lines[i].strip())
                i += 1
            meta[key.strip()] = " ".join(x for x in blk if x)
            continue
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
            val = val[1:-1]
        else:
            assert not UNQUOTED_COLON_SPACE_RX.search(val), f"{key} 含未加引号的 ': '"
        meta[key.strip()] = val
        i += 1
    return meta


def _fences_balanced(text: str) -> bool:
    fence = ""
    for line in text.splitlines():
        m = FENCE_RX.match(line)
        if not m:
            continue
        tok, rest = m.group(1), line[m.end():]
        if not fence and (tok[0] == "~" or "`" not in rest):
            fence = tok
        elif fence and tok[0] == fence[0] and len(tok) >= len(fence) and not rest.strip():
            fence = ""
    return not fence


def _strip_fences(text: str) -> str:
    out: list[str] = []
    fence = ""
    for line in text.splitlines():
        m = FENCE_RX.match(line)
        if m:
            tok, rest = m.group(1), line[m.end():]
            if not fence and (tok[0] == "~" or "`" not in rest):
                fence = tok
                continue
            if fence and tok[0] == fence[0] and len(tok) >= len(fence) and not rest.strip():
                fence = ""
                continue
        if not fence:
            out.append(line)
    return "\n".join(out)


def _non_test_files() -> list[Path]:
    return [
        p for p in sorted(SKILL_DIR.rglob("*"))
        if p.is_file() and not set(p.relative_to(SKILL_DIR).parts).intersection({"tests", "__pycache__"})
    ]


def test_frontmatter_valid_yaml_and_stdlib_fallback():
    skill_text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    m = FRONTMATTER_RX.match(skill_text)
    assert m, "SKILL.md 缺少合法 YAML frontmatter"
    body = m.group(1)

    fallback_meta = _fallback_parse_frontmatter(body)
    if yaml is not None:
        parsed = yaml.safe_load(body)
        assert isinstance(parsed, dict), "frontmatter 顶层必须为 mapping"
        assert parsed == fallback_meta

    assert fallback_meta.get("name") == SKILL_DIR.name == "dual-round-review"
    assert str(fallback_meta.get("license", "")).strip().upper() == "MIT"
    desc = fallback_meta.get("description", "")
    assert isinstance(desc, str) and desc.strip(), "description 不能为空"
    assert len(desc) <= 400, f"description 超出 400 字符预算: {len(desc)}"

    desc_line = next((ln for ln in body.splitlines() if ln.startswith("description:")), "")
    raw_desc = desc_line.partition(":")[2].strip()
    assert len(raw_desc) >= 2 and raw_desc[0] == raw_desc[-1] == '"', "description 须使用双引号包裹"


def test_size_budgets():
    skill_text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    r1_text = (SKILL_DIR / "references" / "round-1-red-team.md").read_text(encoding="utf-8")
    r2_text = (SKILL_DIR / "references" / "round-2-meta-architect.md").read_text(encoding="utf-8")

    assert len(skill_text.splitlines()) <= 90, f"SKILL.md 行数超 90 预算: {len(skill_text.splitlines())}"
    assert len(skill_text.encode("utf-8")) <= 8 * 1024, (
        f"SKILL.md 字节数超 8 KB 预算: {len(skill_text.encode('utf-8'))}"
    )
    assert len(r1_text.splitlines()) <= 80, f"round-1-red-team.md 行数超 80 预算: {len(r1_text.splitlines())}"
    assert len(r2_text.splitlines()) <= 70, f"round-2-meta-architect.md 行数超 70 预算: {len(r2_text.splitlines())}"


def test_markdown_fences_and_links():
    md_files = sorted(p for p in _non_test_files() if p.suffix == ".md")
    assert md_files, "未发现任何 Markdown 文档"
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        rel = md.relative_to(SKILL_DIR)
        assert _fences_balanced(text), f"围栏未闭合: {rel}"

        body = _strip_fences(text)
        for lineno, line in enumerate(body.splitlines(), 1):
            cleaned = INLINE_CODE_RX.sub("", line)
            assert not CROSS_SKILL_RX.search(cleaned), f"发现跨技能相对链接: {rel}:{lineno}"
            for target in MD_LINK_RX.findall(cleaned):
                t = target.strip()
                if t.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                resolved = (md.parent / t.split("#")[0]).resolve()
                assert resolved.exists(), f"技能内部断链: {rel}:{lineno} -> {t}"


def test_retired_v3_files_removed():
    still_present = [rel for rel in RETIRED_V3_PATHS if (SKILL_DIR / rel).exists()]
    assert not still_present, f"退役 V3 文件或目录仍残留: {still_present}"


def test_no_bureaucracy_backflow_and_portability():
    scanned = _non_test_files()
    top_entries = {p.relative_to(SKILL_DIR).parts[0] for p in scanned}
    assert {"SKILL.md", "references", "examples"} <= top_entries

    for path in scanned:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(SKILL_DIR)
        for token in RETIRED_BUREAUCRACY_TOKENS:
            assert token not in text, f"{rel} 含已退役 V3 关键词: {token}"
        for token in PRIVATE_REPO_TOKENS:
            assert token not in text, f"{rel} 含仓库私有路径/引用: {token}"
        for rx in PERSONAL_PATH_PATTERNS:
            assert not rx.search(text), f"{rel} 含个人/绝对路径模式: {rx.pattern}"
        m = VENDOR_MODEL_RX.search(text)
        assert not m, f"{rel} 含硬编码厂商模型名: {m.group(0)}"
