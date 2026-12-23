#!/usr/bin/env python3
"""v60a — 2026-12-24 08:00 제이 지시: 집컴 원격 시간대 변경 + 08:01 피인턴 게임 루틴 시간 확정
"시간을 11시50분부터 3시까지로 변경해"
- 피주임(@3ho8): 23:50 ~ 익일 03:00 전 (기존 23:59 ~ 익일 02:00 전)
- 피인턴(@5ho7) 작업장 3개 게임 통합 일일 루틴: 03:05 ~ 07:20 (07:30 아침 브리핑 전 완료 · 기존 02:05 ~ 23:59 전)
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60"
d["version"] = "v60a"
d["updatedAt"] = "2026-12-24 08:05"

REPL = [
    ("23:59~익일 02:00 전", "23:50~익일 03:00 전"),
    ("23:59~02:00 전", "23:50~03:00 전"),
    ("02:05~23:59 전", "03:05~07:20"),
    ("02:05~23:59", "03:05~07:20"),
]


def swap_str(s):
    for a, b in REPL:
        s = s.replace(a, b)
    return s


def swap_tree(o):
    if isinstance(o, dict):
        return {k: swap_tree(v) for k, v in o.items()}
    if isinstance(o, list):
        return [swap_tree(v) for v in o]
    if isinstance(o, str):
        return swap_str(o)
    return o


# v60에서 새로 쓴 영역만 바꾼다(과거 보고·아누아 회신 마감 23:59 등은 건드리지 않음)
for key in ("team", "floors", "roleDetails", "credits"):
    d[key] = swap_tree(d[key])
for key in ("goalNote", "todayNote", "byAgentNote"):
    d["stats"]["entries"][key] = swap_str(d["stats"]["entries"][key])

# 피인턴 루틴 시간 02:05 → 03:05
for m in d["roleDetails"]["members"]:
    for r in m.get("routine", []):
        r["task"] = r["task"].replace("익일 02:00 전 종료", "익일 03:00 전 종료").replace("02:05~23:59", "03:05~07:20")
p7 = next(m for m in d["roleDetails"]["members"] if m["id"] == "p7")
for r in p7["routine"]:
    if r["time"] == "02:05":
        r["time"] = "03:05"
    r["task"] = swap_str(r["task"])

# 상단 타임라인 routine[0] — 집컴 원격 정기 실행 02:00 → 03:05
rt = d["routine"][0]
assert "집컴 원격" in rt["title"], rt
rt["time"] = "03:05"
rt["note"] = rt["note"].replace(
    "매일 02:00 정기 실행",
    "매일 03:05~07:20 정기 실행(12/24 08:00 시간대 변경 — 피주임 23:50~익일 03:00 전 · 피인턴 게임 루틴 03:05~07:20 · 07:30 아침 브리핑 전 완료)",
)

# v60a 보고·피드·알림 (기존 07:45 보고는 당시 기록으로 그대로 둔다)
rep_text = (
    "재영회장님, 12/24 08:00 지시대로 집컴 원격 시간대를 바꿔 v60a로 배포했습니다. "
    "피주임(@3ho8)은 23:50~익일 03:00 전, 피인턴(@5ho7) 작업장 3개 게임 통합 일일 루틴은 03:05~07:20(07:30 아침 브리핑 전 완료)입니다(기존 피주임 23:59~익일 02:00 전 · 피인턴 02:05~23:59 전). "
    "2F 작업장 역할 카드·2F 층 업무·캐릭터 말풍선·회의실 안내와 응모/당첨 요약, 그리고 캘린더 타임라인의 집컴 원격 정기 실행(02:00→03:05)까지 함께 바꿨습니다. "
    "다른 수치(누적 4,882건 · 오늘 154건 · 당첨 18건 · 수령 8건 · 기대수익 127,000원)와 6F~B1F 19명 구조는 그대로입니다."
)
d["reports"].insert(0, {"at": "08:05", "from": "p1", "to": "captain",
                        "tag": "12/24 08:00 집컴 원격 시간대 변경(피주임 23:50~익일 03:00 전 · 피인턴 게임 03:05~07:20) · v60a 배포",
                        "text": rep_text})
d["feed"].insert(0, {
    "tag": "12/24 08:00 집컴 원격 시간대 변경 · v60a 배포",
    "text": "12/24 08:00 v60a — 집컴 원격 시간대 변경: 피주임 23:50~익일 03:00 전(기존 23:59~익일 02:00 전) · "
            "피인턴 게임 루틴 03:05~07:20(07:30 아침 브리핑 전 완료 · 기존 02:05~23:59 전). 타임라인 집컴 원격 정기 실행 02:00→03:05. "
            "누적 4,882건 · 오늘 154건 · 당첨 18건 · 수령 8건 유지."
})
d["alerts"].insert(0, {
    "id": "al_v60a_20261224", "tag": "집컴 원격 시간 변경",
    "title": "12/24 08:00 v60a — 집컴 원격 시간대 변경 · 피주임 23:50~익일 03:00 전 · 피인턴 게임 루틴 03:05~07:20",
    "body": "2F 작업장 역할 카드·층 업무·캐릭터 말풍선·회의실 안내·응모/당첨 요약+캘린더 타임라인(집컴 원격 정기 실행 02:00→03:05)을 "
            "새 시간대로 바꿨습니다. 그 외 수치·구조 변동 없음.",
    "priority": "normal"
})

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html ----
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
for a, b in REPL[:3]:
    assert a in s, "missing in index: " + a
    s = s.replace(a, b)
assert "02:05~23:59" not in s, "leftover old time in index"
assert s.count("?v=60") == 7
s = s.replace("?v=60", "?v=60a")
assert "바이코 AI 오피스 v60" in s
s = s.replace("바이코 AI 오피스 v60", "바이코 AI 오피스 v60a")
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert "?v=60" in m
m = m.replace("?v=60", "?v=60a")
man.write_text(m, encoding="utf-8")
json.loads(m)

# ---- app.js (캐릭터 말풍선 문구) ----
aj = ROOT / "app.js"
j = aj.read_text(encoding="utf-8")
assert j.count("23:59~02:00 전") == 2 and j.count("02:05~23:59 전") == 2, (j.count("23:59~02:00 전"), j.count("02:05~23:59 전"))
j = j.replace("23:59~02:00 전", "23:50~03:00 전").replace("02:05~23:59 전", "03:05~07:20")
aj.write_text(j, encoding="utf-8")

# ---- README.md ----
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
for a, b in REPL:
    r = r.replace(a, b)
anchor = "### v59 12/23 12:41 뮤즈2 2F 추가"
assert anchor in r
v60a_note = (
    "- **v60a (12/24 08:00 시간대 변경 · 08:01 피인턴 게임 루틴 확정)** — 피주임 `23:50~익일 03:00 전` · 피인턴 작업장 3개 게임 통합 일일 루틴 `03:05~07:20`(07:30 아침 브리핑 전 완료)"
    "(기존 피주임 `23:59~익일 02:00 전` · 피인턴 `02:05~23:59 전`). 캐시 토큰 `?v=60a`, 타임라인 집컴 원격 정기 실행 02:00→03:05.\n"
)
# v60 섹션 끝(빈 줄 앞)에 v60a 줄 추가
marker = "- **자산 캐시 토큰** — `?v=60`(index.html 7곳 · manifest.json 2곳 · 푸터 v60), 멤버 19명 표기.\n"
assert marker in r
r = r.replace(marker, marker + v60a_note, 1)
rd.write_text(r, encoding="utf-8")

print("v60a 갱신 완료:", d["version"], d["updatedAt"], "routine[0]", rt["time"])
