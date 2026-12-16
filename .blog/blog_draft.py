"""백준 풀이가 푸시되면 티스토리 글 초안을 만드는 스크립트.

  detect   <before> <after>          새로 올라온 풀이 폴더를 찾는다
  folder   <problem_id>              문제 번호로 풀이 폴더를 찾는다
  prepare  <folder> <out_dir>        문제 정보 수집, 카드 이미지, Claude 프롬프트
  assemble <out_dir> <id> <ai_json>  Claude 결과로 글(markdown/html)과 이슈 본문 조립

외부 의존성: requests, beautifulsoup4, pillow, markdown
"""

import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOJ_DIR = ROOT / "백준"
FONT_DIR = Path(__file__).resolve().parent / "fonts"
REPO = os.environ.get("GITHUB_REPOSITORY", "Swimming-Yang/PS")
DRAFT_BRANCH = "blog-drafts"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

SOURCE_EXT = {
    ".cc": ("cpp", "C++"), ".cpp": ("cpp", "C++"), ".c": ("c", "C"),
    ".java": ("java", "Java"), ".py": ("python", "Python"), ".kt": ("kotlin", "Kotlin"),
    ".js": ("javascript", "JavaScript"), ".rs": ("rust", "Rust"), ".go": ("go", "Go"),
}
TIER_NAMES = ["Bronze", "Silver", "Gold", "Platinum", "Diamond", "Ruby"]
TIER_COLORS = {  # 메인, 옅은 색
    "Bronze": ("#ad5600", "#f4d7bd"), "Silver": ("#435f7a", "#d6e0ea"),
    "Gold": ("#ec9a00", "#fbe7b8"), "Platinum": ("#1fb98a", "#c9f6e6"),
    "Diamond": ("#00a0e0", "#c4ecfe"), "Ruby": ("#e0005a", "#ffc7dc"),
    "Unrated": ("#7a7a7a", "#e4e4e4"),
}
ROMAN = ["V", "IV", "III", "II", "I"]


# ---------------------------------------------------------------- 풀이 폴더 찾기

def source_file(folder: Path):
    for f in sorted(folder.iterdir()):
        if f.is_file() and f.suffix in SOURCE_EXT:
            return f
    return None


def problem_id(folder: Path):
    m = re.match(r"(\d+)\.", folder.name)
    return int(m.group(1)) if m else None


def cmd_detect(before, after):
    """푸시로 추가·수정된 소스 파일이 있는 풀이 폴더를 출력한다."""
    if not before or set(before) == {"0"}:  # 첫 푸시: 마지막 커밋만 본다
        args = ["git", "-c", "core.quotepath=false", "show", "--name-only", "--format=", after]
    else:
        args = ["git", "-c", "core.quotepath=false", "diff", "--name-only", "--diff-filter=AM", f"{before}..{after}"]
    out = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=True).stdout
    folders = []
    for line in out.splitlines():
        p = ROOT / line
        if not line.startswith("백준/") or p.suffix not in SOURCE_EXT or not p.exists():
            continue
        if problem_id(p.parent) and p.parent not in folders:
            folders.append(p.parent)
    for f in folders:
        print(f.relative_to(ROOT))


def cmd_folder(pid):
    hits = [p for p in BOJ_DIR.rglob(f"{pid}.*") if p.is_dir() and problem_id(p) == int(pid)]
    if not hits:
        sys.exit(f"{pid}번 풀이 폴더를 찾지 못했습니다")
    print(hits[0].relative_to(ROOT))


# ---------------------------------------------------------------- 문제 정보

def tier_of(level):
    if not level:
        return "Unrated", ""
    return TIER_NAMES[(level - 1) // 5], ROMAN[(level - 1) % 5]


WARNINGS = []


def solvedac_get(path):
    """solved.ac API v4 GET. v3는 2026년에 종료(410)됐다.
    SOLVED_AC_CLIENT_ID/SECRET 시크릿이 있으면 앱 인증 헤더를 붙인다."""
    import requests
    headers = {"Accept": "application/json", "User-Agent": "ps-blog-draft/1.0 (+https://github.com/%s)" % REPO}
    cid, secret = os.environ.get("SOLVED_AC_CLIENT_ID"), os.environ.get("SOLVED_AC_CLIENT_SECRET")
    if cid and secret:
        headers.update({"x-client-id": cid, "x-client-secret": secret})
    r = requests.get("https://solved.ac/api/v4" + path, headers=headers, timeout=15)
    if not r.ok:
        raise RuntimeError(f"HTTP {r.status_code} {r.text[:80]}")
    return r.json()


def tag_name(names):
    if isinstance(names, dict):
        v = names.get("ko") or names.get("en")
        return v.get("name") if isinstance(v, dict) else v
    if isinstance(names, list):
        by = {n.get("language"): n.get("name") for n in names if isinstance(n, dict)}
        return by.get("ko") or by.get("en")
    return None


def fetch_solvedac(pid):
    try:
        d = solvedac_get(f"/problems/{pid}")
    except Exception as e:  # noqa: BLE001
        WARNINGS.append(f"solved.ac 조회 실패({str(e)[:120]}): 난이도를 알 수 없어요")
        print(f"solved.ac 조회 실패: {e}", file=sys.stderr)
        return {}
    titles = {t.get("language"): t.get("title") for t in d.get("titles", [])}
    keys = [t["key"] for t in d.get("tags", []) if not t.get("isMeta")]
    names = {}
    if keys:
        try:
            names = {t["key"]: tag_name(t.get("names")) for t in solvedac_get("/tags").get("tags", [])}
        except Exception as e:  # noqa: BLE001
            print(f"solved.ac 태그 이름 조회 실패: {e}", file=sys.stderr)
    return {"title": titles.get("ko") or next(iter(titles.values()), None),
            "level": d.get("level", 0), "tags": [names.get(k) or k for k in keys]}


def fetch_boj(pid):
    import requests
    from bs4 import BeautifulSoup
    try:
        r = requests.get(f"https://www.acmicpc.net/problem/{pid}",
                         headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"}, timeout=15)
        r.raise_for_status()
    except Exception as e:  # noqa: BLE001
        WARNINGS.append(f"백준 문제 페이지 조회 실패({str(e)[:120]}): 시간·메모리 제한이 비어 있어요")
        print(f"백준 문제 페이지 조회 실패: {e}", file=sys.stderr)
        return {}
    soup = BeautifulSoup(r.text, "html.parser")
    info = {}
    table = soup.select_one("#problem-info")
    if table:
        heads = [th.get_text(strip=True) for th in table.select("thead th")]
        cells = [td.get_text(" ", strip=True) for td in table.select("tbody td")]
        row = dict(zip(heads, cells))
        info["time_limit"] = row.get("시간 제한")
        info["memory_limit"] = row.get("메모리 제한")
    for key, sel in [("description", "#problem_description"), ("input", "#problem_input"),
                     ("output", "#problem_output"), ("limit", "#problem_limit")]:
        el = soup.select_one(sel)
        if el:
            info[key] = el.get_text("\n", strip=True)
    tags = [a.get_text(strip=True) for a in soup.select("a.spoiler-link[href^=\"/problem/tag/\"]")]
    if tags:
        info["tags"] = list(dict.fromkeys(tags))
    title = soup.select_one("#problem_title")
    if title:
        info["title"] = title.get_text(strip=True)
    return info


def read_result(folder: Path, pid):
    """언어, 메모리, 시간을 solved.json 또는 README에서 읽는다."""
    res = {}
    sj = BOJ_DIR / "solved.json"
    if sj.exists():
        try:
            for s in json.loads(sj.read_text(encoding="utf-8")).get("solved", []):
                if int(s.get("id", 0)) == pid:
                    res = {"language": s.get("language"), "memory": s.get("memory"), "time": s.get("time")}
        except ValueError:
            pass
    readme = folder / "README.md"
    if not res.get("memory") and readme.exists():
        t = readme.read_text(encoding="utf-8")
        m = re.search(r"메모리:\s*(\d+)\s*KB,\s*시간:\s*(\d+)\s*ms,\s*언어:\s*([^\n]+)", t)
        if m:
            res = {"memory": m.group(1), "time": m.group(2), "language": m.group(3).strip()}
        else:
            m = re.search(r"\|\s*([^|\n]+?)\s*\|\s*(\d+)\s*KB\s*\|\s*(\d+)\s*ms\s*\|", t)
            if m:
                res = {"language": m.group(1), "memory": m.group(2), "time": m.group(3)}
    return res


# ---------------------------------------------------------------- 카드 이미지

def font(weight, size):
    from PIL import ImageFont
    return ImageFont.truetype(str(FONT_DIR / f"LINESeedKR-{weight}.woff2"), size)


def draw_card(pid, title, tier, level, tags, lang, out: Path):
    from PIL import Image, ImageDraw
    W, H, S = 1200, 630, 2
    im = Image.new("RGB", (W * S, H * S), "#faf7f2")
    d = ImageDraw.Draw(im)
    main, light = TIER_COLORS[tier]
    d.rectangle([0, 0, 28 * S, H * S], fill=main)
    d.ellipse([(W - 260) * S, -220 * S, (W + 220) * S, 260 * S], fill=light)
    x = 96 * S
    d.text((x, 92 * S), f"BAEKJOON  {pid}", font=font("Bd", 34 * S), fill="#7a583a")
    size = 96
    while d.textlength(title, font=font("Bd", size * S)) > (W - 200) * S and size > 44:
        size -= 4
    d.text((x, 160 * S), title, font=font("Bd", size * S), fill="#1f1a17")

    cy, cx, r = 380 * S, x + 46 * S, 46 * S
    pts = [(cx + r * math.cos(math.radians(60 * i - 90)), cy + r * math.sin(math.radians(60 * i - 90)))
           for i in range(6)]
    d.polygon(pts, fill=main)
    num = str(5 - ROMAN.index(level)) if level else "?"
    d.text((cx, cy), num, font=font("Bd", 44 * S), fill="white", anchor="mm")
    d.text((x + 116 * S, cy), f"{tier} {level}".strip(), font=font("Bd", 52 * S), fill=main, anchor="lm")

    tx, ty = x, 470 * S
    for t in tags[:4]:
        f = font("Rg", 28 * S)
        tw = d.textlength("#" + t, font=f)
        if tx + tw + 36 * S > (W - 220) * S:
            break
        d.rounded_rectangle([tx, ty, tx + tw + 36 * S, ty + 52 * S], radius=26 * S, fill="#efe7dc")
        d.text((tx + 18 * S, ty + 26 * S), "#" + t, font=f, fill="#7a583a", anchor="lm")
        tx += tw + 52 * S
    d.text(((W - 64) * S, (H - 56) * S), f"{lang} 풀이", font=font("Rg", 28 * S), fill="#9b8a7a", anchor="rm")
    out.parent.mkdir(parents=True, exist_ok=True)
    im.resize((W, H), Image.LANCZOS).save(out)


# ---------------------------------------------------------------- prepare

PROMPT = """너는 백준 풀이 블로그 글의 본문을 쓰는 도우미다. 아래 문제 정보와 내가 제출한 코드를 보고 JSON으로만 답하라.

규칙
- 한국어, 블로그 문체(~다 체). 이모지는 절대 쓰지 않는다.
- 문제 원문을 그대로 옮기지 말고 짧게 요약한다.
- 접근방법은 '내 코드'가 실제로 하는 방식을 설명한다. 다른 방식으로 바꿔 설명하지 않는다.
- 핵심 아이디어는 **굵게** 강조하고, 코드 조각은 `백틱`으로 감싼다.
- AI 의견은 내 코드 기준으로 구체적으로 쓴다. 해당 사항이 없으면 그렇다고 짧게 쓴다.

JSON 필드
- summary: 문제를 1~2문장으로 요약
- constraints: 입력 제약 조건 목록 (예: "1 ≤ N ≤ 100,000"). 문제 정보가 없으면 아는 범위에서, 모르면 빈 배열
- approach: 접근방법 문단 목록 (2~4개)
- syntax: 이 코드에서 기억해 둘 문법/함수 1~3개. 각각 title, desc(한 문장), code(짧은 예시)
- ai: complexity(시간·공간 복잡도 평가), faster(더 빠르게/효율적으로), cleanup(코드 정리), alternative(다른 풀이)

문제 정보
{problem}

내 코드 ({lang})
```{fence}
{code}
```
"""

SCHEMA = {
    "type": "object",
    "required": ["summary", "constraints", "approach", "syntax", "ai"],
    "properties": {
        "summary": {"type": "string"},
        "constraints": {"type": "array", "items": {"type": "string"}},
        "approach": {"type": "array", "items": {"type": "string"}},
        "syntax": {"type": "array", "items": {
            "type": "object", "required": ["title", "desc", "code"],
            "properties": {"title": {"type": "string"}, "desc": {"type": "string"}, "code": {"type": "string"}}}},
        "ai": {"type": "object", "required": ["complexity", "faster", "cleanup", "alternative"],
               "properties": {k: {"type": "string"} for k in ["complexity", "faster", "cleanup", "alternative"]}},
    },
}


def cmd_prepare(folder_rel, out_dir):
    folder = ROOT / folder_rel
    out = Path(out_dir)
    pid = problem_id(folder)
    src = source_file(folder)
    if not src:
        sys.exit(f"{folder_rel}: 소스 파일이 없습니다")
    fence, lang = SOURCE_EXT[src.suffix]
    code = src.read_text(encoding="utf-8").rstrip()

    sac = fetch_solvedac(pid)
    boj = fetch_boj(pid)
    result = read_result(folder, pid)
    title = sac.get("title") or boj.get("title") or folder.name.split(". ", 1)[-1]
    tier, level = tier_of(sac.get("level", 0))

    ctx = {
        "id": pid, "title": title, "tier": tier, "level": level,
        "tags": sac.get("tags") or boj.get("tags", []), "warnings": WARNINGS,
        "lang": lang, "fence": fence, "code": code,
        "language": result.get("language") or lang,
        "memory": result.get("memory"), "time": result.get("time"),
        "time_limit": boj.get("time_limit"), "memory_limit": boj.get("memory_limit"),
        "folder": folder_rel,
    }
    work = out / "work" / str(pid)
    work.mkdir(parents=True, exist_ok=True)
    (work / "context.json").write_text(json.dumps(ctx, ensure_ascii=False, indent=1), encoding="utf-8")

    problem = "\n\n".join(f"[{k}]\n{boj[k]}" for k in ["description", "input", "output", "limit"] if boj.get(k))
    problem = problem or f"(문제 페이지를 가져오지 못했다. 백준 {pid}번 '{title}' 문제다.)"
    (work / "prompt.txt").write_text(
        PROMPT.format(problem=problem[:6000], lang=lang, fence=fence, code=code[:12000]), encoding="utf-8")
    (work / "schema.json").write_text(json.dumps(SCHEMA, ensure_ascii=False), encoding="utf-8")

    draw_card(pid, title, tier, level, ctx["tags"], lang, out / "cards" / f"{pid}.png")
    print(work)


# ---------------------------------------------------------------- assemble

def load_ai(path):
    """claude -p --output-format json 결과에서 본문 JSON을 꺼낸다. 실패하면 빈칸으로 둔다."""
    try:
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if isinstance(raw, dict) and isinstance(raw.get("structured_output"), dict):
        return raw["structured_output"]
    text = raw.get("result", "") if isinstance(raw, dict) else ""
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except ValueError:
        return None


def build_markdown(ctx, ai, card_url):
    todo = "(직접 작성)"
    ai = ai or {}
    a = ai.get("ai", {})
    tier_txt = f"{ctx['tier']} {ctx['level']}".strip()
    mine = " / ".join(x for x in [ctx["language"],
                                  f"{ctx['memory']} KB" if ctx.get("memory") else "",
                                  f"{ctx['time']} ms" if ctx.get("time") else ""] if x)
    L = [f"![BOJ {ctx['id']} {ctx['title']} {tier_txt}]({card_url})", "",
         "## 문제 정보", "", "---", "",
         "| 시간 제한 | 메모리 제한 | 내 결과 |", "|---|---|---|",
         f"| {ctx.get('time_limit') or '-'} | {ctx.get('memory_limit') or '-'} | {mine or '-'} |", ""]
    cons = ai.get("constraints") or []
    if cons:
        L += ["### 제약 조건", ""] + [f"- {c}" for c in cons] + [""]
    L += ["### 문제 요약", "", ai.get("summary") or todo, "",
          f"[문제 보기](https://www.acmicpc.net/problem/{ctx['id']})", "",
          "## 접근방법", "", "---", ""]
    for p in ai.get("approach") or [todo]:
        L += [p, ""]
    L += ["## 코드", "", "---", "", f"```{ctx['fence']}", ctx["code"], "```", "",
          "## 기억할 문법", "", "---", ""]
    syn = ai.get("syntax") or []
    if not syn:
        L += [todo, ""]
    for s in syn:
        L += [f"### {s['title']}", "", s["desc"], "", f"```{ctx['fence']}", s["code"].rstrip(), "```", ""]
    L += ["## AI 의견", "", "---", ""]
    for key, head in [("complexity", "복잡도"), ("faster", "더 빠르게"),
                      ("cleanup", "코드 정리"), ("alternative", "다른 풀이")]:
        L += [f"### {head}", "", a.get(key) or todo, ""]
    return "\n".join(L).rstrip() + "\n"


def cmd_assemble(out_dir, pid, ai_path):
    import markdown as md
    out = Path(out_dir)
    ctx = json.loads((out / "work" / str(pid) / "context.json").read_text(encoding="utf-8"))
    ai = load_ai(ai_path)
    card_url = f"https://raw.githubusercontent.com/{REPO}/{DRAFT_BRANCH}/cards/{pid}.png"
    post_title = f"[{ctx['lang']}]BOJ {ctx['id']} {ctx['title']}"
    tier_txt = f"{ctx['tier']} {ctx['level']}".strip()
    tags = ", ".join(dict.fromkeys(["백준", "BOJ", ctx["lang"], *ctx["tags"], *([tier_txt] if ctx["level"] else [])]))
    body_md = build_markdown(ctx, ai, card_url)
    body_html = md.markdown(body_md, extensions=["tables", "fenced_code"])

    drafts = out / "drafts"
    drafts.mkdir(parents=True, exist_ok=True)
    (drafts / f"{pid}.md").write_text(body_md, encoding="utf-8")
    (drafts / f"{pid}.html").write_text(body_html, encoding="utf-8")

    logo = out / "assets" / "boj-logo.png"
    logo_line = (f"[백준 로고 받기](https://raw.githubusercontent.com/{REPO}/{DRAFT_BRANCH}/assets/boj-logo.png)"
                 if logo.exists() else "백준 로고 (blog-drafts 브랜치 assets/boj-logo.png에 한 번 넣어 두면 여기 링크가 생겨요)")
    warns = list(ctx.get("warnings", []))
    if not ai:
        warns.append("Claude 설명을 만들지 못해 (직접 작성) 칸이 남아 있어요")
    note = "".join(f"\n> 주의: {w}" for w in warns) + ("\n" if warns else "")
    issue = f"""**제목** `{post_title}`
**카테고리** CS > PS
**태그** `{tags}`
**썸네일** {logo_line} 를 글에 올리고 대표이미지로 지정
**맨 위 이미지** [카드 이미지 받기]({card_url})
{note}
### 붙여넣는 방법
티스토리 글쓰기에서 기본모드를 **마크다운**으로 바꾸고 아래 블록 전체를 붙여 넣으세요. 마크다운 모드가 불편하면 맨 아래 HTML 블록을 **HTML** 모드에 붙여도 돼요. 발행했으면 이 이슈를 닫아 주세요.

````markdown
{body_md}````

<details><summary>HTML 버전</summary>

````html
{body_html}
````
</details>

<details><summary>미리보기</summary>

{body_md}
</details>
"""
    if len(issue) > 60000:  # 이슈 본문 한도(65536자) 안쪽으로 미리보기와 HTML을 뺀다
        issue = issue[:issue.index("<details><summary>HTML")]
    (out / "work" / str(pid) / "issue.md").write_text(issue, encoding="utf-8")
    (out / "work" / str(pid) / "issue_title.txt").write_text(f"[블로그 초안] {post_title}", encoding="utf-8")
    print(out / "work" / str(pid) / "issue.md")


if __name__ == "__main__":
    c, *a = sys.argv[1:]
    {"detect": cmd_detect, "folder": cmd_folder, "prepare": cmd_prepare, "assemble": cmd_assemble}[c](*a)
