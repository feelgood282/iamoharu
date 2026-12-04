#!/usr/bin/env python3
"""결 고운 하루 노트 목록 만들기 (새 디자인, 2026-12-04)

노트 정보는 data/notes.json 한 곳에서 관리한다. 새 노트를 내면
notes 배열 맨 위에 한 줄(객체)을 추가하고 이 스크립트를 실행한다:

    python3 tools/build_notes.py

- index.html  : <!--notes:home--> … <!--/notes:home-->  분야마다 최신 노트 1편씩 6장
- notes.html  : <!--notes:chips-->, <!--notes:cards-->, <!--notes:list-->, <!--notes:count--> 자리
날짜(date) 기준 최신순으로 정렬하므로 배열 순서가 조금 틀려도 된다.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "data/notes.json").read_text())
CATS = data["cats"]
CI = {c: i + 1 for i, c in enumerate(CATS)}
notes = sorted(enumerate(data["notes"]), key=lambda x: (x[1]["date"], -x[0]), reverse=True)
notes = [n for _, n in notes]
esc = lambda s: html.escape(s, quote=True)


def latest():
    seen, out = set(), []
    for n in notes:
        if n["cat"] not in seen:
            seen.add(n["cat"])
            out.append(n)
    return sorted(out, key=lambda n: CI[n["cat"]])


def card(n, summary):
    c = CI[n["cat"]]
    s = f'<p class="nsum">{esc(n["desc"])}</p>' if summary else ""
    return (f'<a class="note c{c}" data-c="{c}" href="{n["url"]}"><img src="{n["img"]}" width="768" height="512" loading="lazy" alt="{esc(n["alt"])}">'
            f'<div class="meta"><span>{esc(n["cat"])}</span><span>{n["date"]}</span></div><h3>{esc(n["title"])}</h3>{s}</a>')


def row(n):
    c = CI[n["cat"]]
    t = n["title"] + (f' ({n["sub"]})' if n.get("sub") else "")
    return (f'<li class="c{c}" data-c="{c}"><a href="{n["url"]}"><span class="cat"><i></i>{esc(n["cat"])}</span>'
            f'<span class="t">{esc(t)}</span><time>{n["date"]}</time></a></li>')


def chips():
    out = f'<button type="button" class="fchip on" data-c="0">전체 <b>{len(notes)}</b></button>'
    for c in CATS:
        k = sum(1 for n in notes if n["cat"] == c)
        out += f'<button type="button" class="fchip c{CI[c]}" data-c="{CI[c]}"><i></i>{esc(c)} <b>{k}</b></button>'
    return out


def put(text, name, inner):
    pat = re.compile(rf"(<!--notes:{name}-->).*?(<!--/notes:{name}-->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"자리 표시 <!--notes:{name}--> 를 찾지 못했습니다")
    return pat.sub(lambda m: m.group(1) + inner + m.group(2), text)


home = (ROOT / "index.html").read_text()
home = put(home, "home", "\n" + "\n".join(card(n, False) for n in latest()) + "\n")
(ROOT / "index.html").write_text(home)

page = (ROOT / "notes.html").read_text()
page = put(page, "chips", chips())
page = put(page, "cards", "".join(card(n, True) for n in latest()))
page = put(page, "list", "".join(row(n) for n in notes))
page = put(page, "count", f"{len(notes)}편")
(ROOT / "notes.html").write_text(page)
print(f"노트 {len(notes)}편, 분야별 최신 {len(latest())}장 반영")
