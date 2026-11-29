#!/usr/bin/env python3
"""SFC 겨울대회 전국 현황 — 페이지 빌드 스크립트.

사용법:
    python3 build.py                 # 자료 기준일 = 오늘(KST)
    python3 build.py --date 2026.11.29

src/univ.json(대학생대회)·src/youth.json(중고생대회) 과 src/template.html, src/request.html,
src/site.css, src/assets/* 를 합쳐 루트의 index.html, youth.html, request.html 을 만든다.
루트 .html 은 직접 고치지 말고 항상 이 스크립트로 만든다.
"""
import argparse, base64, datetime, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
A = SRC / "assets"
PAGES = [("univ.json", "index.html"), ("youth.json", "youth.html")]
NEED = ["id", "short", "region", "date", "place", "speaker", "fee", "staff", "x", "y"]


def tabs(active):
    items = [("index.html", "대학생대회"), ("youth.html", "중고생대회"), ("request.html", "수정요청")]
    return "".join(f'<a href="{h}"{" class=\"on\" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in items)


def check(name, page):
    probs, ids = [], set()
    for e in page["events"]:
        for k in NEED:
            if k not in e or e[k] in ("", None):
                probs.append(f"{name} / {e.get('region', '?')}: '{k}' 없음 (모르면 '미정')")
        if e.get("id") in ids:
            probs.append(f"{name}: id 중복 '{e['id']}'")
        ids.add(e.get("id"))
        for a in e.get("instagram", []):
            if a["handle"].startswith("@") or "/" in a["handle"]:
                probs.append(f"{name} / {e['region']}: 인스타는 아이디만 (@, URL 없이) — '{a['handle']}'")
        if not (0 <= e.get("x", -1) <= 100 and 0 <= e.get("y", -1) <= 100):
            probs.append(f"{name} / {e['region']}: 지도 좌표 x·y 는 0~100(%)")
    return probs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="자료 기준일 (예: 2026.11.29). 생략하면 오늘(KST)")
    args = ap.parse_args()
    date = args.date or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%Y.%m.%d")

    css = (SRC / "site.css").read_text(encoding="utf-8")
    svg = lambda f: (A / f).read_text(encoding="utf-8")
    common = {"__SFC__": svg("sfc.svg"), "__HAK__": svg("hakshin.svg"), "__SFCW__": svg("student-for-christ.svg")}
    mapsrc = "data:image/jpeg;base64," + base64.b64encode((A / "map.jpg").read_bytes()).decode()
    t = (SRC / "template.html").read_text(encoding="utf-8")

    names, problems = {}, []
    for src, out in PAGES:
        page = json.loads((SRC / src).read_text(encoding="utf-8"))
        problems += check(src, page)
        names[page["type"]] = [e["region"] for e in page["events"]]
        note = f'<p class="note">{page["note"]}</p>' if page.get("note") else ""
        rep = {**common, "__CSS__": css, "__MAP__": mapsrc, "__TABS__": tabs(out), "__TITLE__": page["title"],
               "__H1__": page["h1"], "__LEAD__": page["lead"], "__TYPE__": page["type"], "__NOTE__": note,
               "__MAPCLS__": "" if page.get("labels") else " dots", "__DATE__": date,
               "__DATA__": json.dumps(page, ensure_ascii=False)}
        html = t
        for k, v in rep.items():
            html = html.replace(k, v)
        (ROOT / out).write_text(html, encoding="utf-8")
        print(f"✓ {out}  ({len(page['events'])}개 대회, {len(html)//1024} KB)")

    r = (SRC / "request.html").read_text(encoding="utf-8")
    rep = {**common, "__CSS__": css, "__REQCSS__": (SRC / "request.css").read_text(encoding="utf-8"),
           "__TABS__": tabs("request.html"), "__EVENTS__": json.dumps(names, ensure_ascii=False)}
    for k, v in rep.items():
        r = r.replace(k, v)
    (ROOT / "request.html").write_text(r, encoding="utf-8")
    print("✓ request.html")

    if problems:
        print("⚠️  확인 필요:\n  - " + "\n  - ".join(problems))


if __name__ == "__main__":
    main()
