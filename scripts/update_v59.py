#!/usr/bin/env python3
"""v59 — 2026-12-23 12:41 제이 추가 지시: 뮤즈2 2F 추가 · 뮤즈1/뮤즈2 분담

"2층에 뮤즈2 추가하자 / 인스타 팔로우 하루 10개제한이있네 /
 뮤즈1.2가 나눠서 인스타 스레드 진행하게하고 / 겹치지않게 잘관리해라"

[반영]
- 기존 뮤즈(id muse) → 뮤즈1(id muse1, 홀수 번호 전담)
- 뮤즈2(id muse2, 짝수 번호 전담) 2F 추가
- 인스타 팔로우 하루 10건 제한(뮤즈별) 명시 · 뮤즈1·뮤즈2 중복 방지 선점 관리
- 총 15명: 5F 2 · 4F 2 · 3F 2 · 2F 5(피주임·피사원·피인턴·뮤즈1·뮤즈2) · 1F 4
- 누적 응모 4,606건 · 오늘 14건 · 당첨 17건 · 수령 7건 · 기대수익 127,000원 유지
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v58"
d["version"] = "v59"
d["updatedAt"] = "2026-12-23 12:41"

MUSE_NOTION = "https://app.notion.com/p/43ff4b47c1da81ea8e9afde6c2bf6f1d"
WORKROOM = "노션 「🎨 뮤즈 전용 · 인스타·쓰레드 응모 작업실」"
LIMIT = "인스타 팔로우 하루 10건 제한(계정별)"

# ---- 명단 / 지휘 체계 ----
assert "피인턴 · 뮤즈 · 키노예1" in d["roster"]
d["roster"] = d["roster"].replace("피인턴 · 뮤즈 · 키노예1", "피인턴 · 뮤즈1 · 뮤즈2 · 키노예1")
assert d["roster"].count(" · ") == 14

ci = [c["id"] for c in d["chain"]].index("muse")
d["chain"][ci] = {"id": "muse1", "name": "뮤즈1", "role": "SNS 전담", "tone": "pink"}
d["chain"].insert(ci + 1, {"id": "muse2", "name": "뮤즈2", "role": "SNS 전담", "tone": "lavender"})

# ---- 팀 ----
ti = [t["id"] for t in d["team"]].index("muse")
old_muse = d["team"][ti]

muse1 = dict(old_muse)
muse1.update({
    "id": "muse1",
    "name": "뮤즈1",
    "color": "pink",
    "note": (
        f"2F 작업장 · 12/23 12:41 뮤즈1·뮤즈2 2인 체제 — 인스타그램·쓰레드(Threads) 응모 홀수 번호 전담 · "
        f"{LIMIT} · {WORKROOM} 연동({MUSE_NOTION}) · 대기 27건 · 뮤즈2와 겹치지 않게 선점 관리"
    ),
    "duties": [
        "인스타그램 응모(홀수 번호 전담)",
        "쓰레드(Threads) 응모(홀수 번호 전담)",
        f"{LIMIT} 준수",
        "노션 작업실 선점 체크 · 뮤즈2와 중복 방지",
    ],
    "statusLine": "12/23 합류 · 홀수 번호 · 팔로우 하루 10건 제한",
})
muse2 = dict(muse1)
muse2.update({
    "id": "muse2",
    "name": "뮤즈2",
    "color": "lavender",
    "note": (
        f"2F 작업장 · 12/23 12:41 추가 — 인스타그램·쓰레드(Threads) 응모 짝수 번호 전담 · "
        f"{LIMIT} · {WORKROOM} 연동({MUSE_NOTION}) · 대기 27건 · 뮤즈1과 겹치지 않게 선점 관리"
    ),
    "duties": [
        "인스타그램 응모(짝수 번호 전담)",
        "쓰레드(Threads) 응모(짝수 번호 전담)",
        f"{LIMIT} 준수",
        "노션 작업실 선점 체크 · 뮤즈1과 중복 방지",
    ],
    "statusLine": "12/23 합류 · 짝수 번호 · 팔로우 하루 10건 제한",
})
d["team"][ti] = muse1
d["team"].insert(ti + 1, muse2)
assert len(d["team"]) == 15

# ---- 층 ----
floors = {f["id"]: f for f in d["floors"]}

f5 = floors["5"]
f5["line"] = "피비서 · [12/23 12:41] v59 배포 · 5개 층 15명 체제(뮤즈1·뮤즈2 2F 합류) · 누적 4,606건 · 당첨 17건"
f5["tasks"] = [
    ("🎨 뮤즈1·뮤즈2 2F 합류 — 인스타그램·쓰레드 2인 분담(홀수/짝수 · 뮤즈별 인스타 팔로우 하루 10건 제한) · "
     "5개 층 15명 체제(5F 2 · 4F 2 · 3F 2 · 2F 5 · 1F 4)")
    if t.startswith("🎨 뮤즈 2F 합류") else t
    for t in f5["tasks"]
]

f2 = floors["2"]
f2["members"] = "피주임 · 피사원 · 피인턴 · 뮤즈1 · 뮤즈2"
f2["agents"] = ["p6", "p2", "p7", "muse1", "muse2"]
f2["line"] = (
    "피비서 · [12/23 12:41] v59 — 2F 5인 체제(피주임·피사원·피인턴·뮤즈1·뮤즈2) · "
    "2F 누적 3,928건(피주임 651 · 피사원 1,699 · 피인턴 1,578 · 뮤즈1 0 · 뮤즈2 0) · 인스타·쓰레드 2인 분담"
)
new_tasks = []
for t in f2["tasks"]:
    if t.startswith("🎟️ 2F 누적"):
        t = ("🎟️ 2F 누적 3,928건 (피주임 651 + 피사원 1,699 + 피인턴 1,578 + 뮤즈1 0 + 뮤즈2 0) · "
             "12/23 12:41 2F 5인 체제")
    elif t.startswith("🎨 뮤즈"):
        t = ("🎨 뮤즈1·뮤즈2 — 인스타그램·쓰레드(Threads) 응모 2인 분담(홀수/짝수 · "
             "뮤즈별 인스타 팔로우 하루 10건 제한 → 합산 하루 20건) · "
             f"{WORKROOM} 연동 · 대기 27건 · 겹치지 않게 선점 관리")
    new_tasks.append(t)
f2["tasks"] = new_tasks

# ---- 역할 디테일 ----
members = d["roleDetails"]["members"]
mi = [m["id"] for m in members].index("muse")
old_rd = members[mi]

rd1 = dict(old_rd)
rd1.update({
    "id": "muse1",
    "name": "뮤즈1",
    "mission": (
        f"2F 작업장 · 인스타그램·쓰레드(Threads) 응모 전담 — 홀수 번호 · {LIMIT} · "
        f"{WORKROOM} 연동 · 뮤즈2와 중복 방지 선점 관리"
    ),
    "relay": "2F 작업장에서 완료·막힘·제외를 노션 작업실에 기록(선점표 포함) → 피비서 보고",
    "routine": [
        {"time": "수시", "task": "인스타그램 이벤트 응모 — 홀수 번호 담당 (팔로우·좋아요·댓글·스토리) · 팔로우는 하루 10건까지"},
        {"time": "수시", "task": "쓰레드(Threads) 이벤트 응모 — 홀수 번호 담당 (댓글·리포스트)"},
        {"time": "수시", "task": "응모 전 노션 선점표 확인 — 뮤즈2가 이미 잡은 이벤트는 건너뛰기"},
        {"time": "수시", "task": f"{WORKROOM} 완료 체크"},
        {"time": "21:30", "task": "당일 완료·막힘·제외 정리 보고"},
    ],
    "goals": [
        {"text": "2F 자리·캐릭터 배치", "done": True},
        {"text": f"{WORKROOM} 연동", "done": True},
        {"text": "12/23 12:41 뮤즈2 합류 — 홀수/짝수 분담 · 인스타 팔로우 하루 10건 제한 반영", "done": True},
        {"text": "인스타·쓰레드 대기 27건 2인 분담 응모 시작", "done": False},
    ],
})
rd2 = json.loads(json.dumps(rd1, ensure_ascii=False))
rd2.update({
    "id": "muse2",
    "name": "뮤즈2",
    "mission": (
        f"2F 작업장 · 인스타그램·쓰레드(Threads) 응모 전담 — 짝수 번호 · {LIMIT} · "
        f"{WORKROOM} 연동 · 뮤즈1과 중복 방지 선점 관리"
    ),
    "routine": [
        {"time": "수시", "task": "인스타그램 이벤트 응모 — 짝수 번호 담당 (팔로우·좋아요·댓글·스토리) · 팔로우는 하루 10건까지"},
        {"time": "수시", "task": "쓰레드(Threads) 이벤트 응모 — 짝수 번호 담당 (댓글·리포스트)"},
        {"time": "수시", "task": "응모 전 노션 선점표 확인 — 뮤즈1이 이미 잡은 이벤트는 건너뛰기"},
        {"time": "수시", "task": f"{WORKROOM} 완료 체크"},
        {"time": "21:30", "task": "당일 완료·막힘·제외 정리 보고"},
    ],
    "goals": [
        {"text": "2F 자리·캐릭터 배치", "done": True},
        {"text": f"{WORKROOM} 연동", "done": True},
        {"text": "12/23 12:41 뮤즈2 합류 — 짝수 번호 전담 · 인스타 팔로우 하루 10건 제한", "done": True},
        {"text": "인스타·쓰레드 대기 27건 2인 분담 응모 시작", "done": False},
    ],
})
members[mi] = rd1
members.insert(mi + 1, rd2)
assert len(members) == 15
d["roleDetails"]["note"] = (
    "진행률은 오늘 목표 중 완료 개수로 앱이 자동 계산합니다(수기 % 없음). "
    "12/23 12:41 역할 개편 — 5개 층 15명(5F 2 · 4F 2 · 3F 2 · 2F 5 · 1F 4) 체제 · 뮤즈1·뮤즈2 2인 분담."
)

# ---- 게이트 / 파이프라인 ----
g = d["gates"]
g["note"] = g["note"].replace("2F 4인(피주임·피사원·피인턴·뮤즈)", "2F 5인(피주임·피사원·피인턴·뮤즈1·뮤즈2)")
g["items"][2]["owners"][0] = "피주임·피사원·피인턴·뮤즈1·뮤즈2(2F 실행)"
g["items"][2]["steps"][0] = "2F 5인·1F 키노예 실행"
d["pipeline"][2]["note"] = d["pipeline"][2]["note"].replace(
    "2F 4인(피주임·피사원·피인턴·뮤즈)", "2F 5인(피주임·피사원·피인턴·뮤즈1·뮤즈2)"
)

# ---- 응모 현황 ----
e = d["stats"]["entries"]
assert e["total"] == 4606 and e["today"] == 14
tb = e["todayBy"]
assert tb.pop("muse") == 0
tb["muse1"] = 0
tb["muse2"] = 0
e["todayBy"] = {"p6": tb["p6"], "p2": tb["p2"], "p7": tb["p7"], "muse1": 0, "muse2": 0,
                "k1": tb["k1"], "k2": tb["k2"], "k3": tb["k3"]}
by = e["byAgent"]
assert by.pop("muse") == {"today": 0, "total": 0}
new_by = {}
for k, v in by.items():
    new_by[k] = v
    if k == "p7":
        new_by["muse1"] = {"today": 0, "total": 0}
        new_by["muse2"] = {"today": 0, "total": 0}
e["byAgent"] = new_by

e["goalNote"] = e["goalNote"].replace("12/23 12:33 기준", "12/23 12:41 기준").replace(
    "12/23 12:33 역할 개편: 2F 4인(피주임·피사원·피인턴·뮤즈) / 1F 키노예1·2·3 + 버드(네이버 리서치 전담).",
    "12/23 12:33 역할 개편 + 12:41 뮤즈2 추가: 2F 5인(피주임·피사원·피인턴·뮤즈1·뮤즈2) / 1F 키노예1·2·3 + 버드(네이버 리서치 전담).",
)
e["todayNote"] = e["todayNote"].replace("12/23 12:33 기준", "12/23 12:41 기준").replace(
    "12/23 12:33 역할 개편 — 2F 4인:",
    "12/23 12:33 역할 개편 + 12:41 뮤즈2 추가 — 2F 5인:",
).replace(
    "· 뮤즈(인스타그램·쓰레드, 12/23 합류 · 누적 0 · 대기 27건).",
    "· 뮤즈1·뮤즈2(인스타그램·쓰레드 2인 분담 — 홀수/짝수 번호 · 인스타 팔로우 하루 10건 제한(계정별) · 12/23 합류 · 누적 0 · 대기 27건 · 겹치지 않게 선점 관리).",
)
e["byAgentNote"] = e["byAgentNote"].replace("12/23 12:33 기준", "12/23 12:41 기준").replace(
    "뮤즈 0(12/23 합류 · 인스타·쓰레드 27건 대기)",
    "뮤즈1 0 · 뮤즈2 0(12/23 합류 · 인스타·쓰레드 27건 대기 · 홀수/짝수 분담 · 팔로우 하루 10건 제한)",
)
assert "뮤즈1 0 · 뮤즈2 0" in e["byAgentNote"] and "뮤즈1·뮤즈2" in e["todayNote"]

t = d["stats"]["tracking"]
t["note"] = t["note"].replace(
    " 12/23 12:33 역할 개편(5개 층 14명 · 뮤즈 2F 합류) 반영, 응모 건수·당첨 수치는 그대로입니다.",
    " 12/23 12:41 뮤즈1·뮤즈2 2인 체제(5개 층 15명 · 2F 5인) 반영, 응모 건수·당첨 수치는 그대로입니다.",
)
a = d["stats"]["awards"]
a["note"] = a["note"].replace("12/23 12:33 기준", "12/23 12:41 기준", 1)

# ---- 크레딧 탭 ----
creds = d["credits"]["agents"]
ki = [c["id"] for c in creds].index("muse")
c1 = creds[ki]
c1["id"] = "muse1"
c1["note"] = (
    f"인스타그램·쓰레드(Threads) 응모 전담 — 홀수 번호 · {LIMIT} · {WORKROOM} 연동 · 12/23 합류"
)
c2 = dict(c1)
c2["id"] = "muse2"
c2["note"] = (
    f"인스타그램·쓰레드(Threads) 응모 전담 — 짝수 번호 · {LIMIT} · {WORKROOM} 연동 · 12/23 합류"
)
creds[ki] = c1
creds.insert(ki + 1, c2)

# ---- 보고 · 피드 · 알림 ----
report_text = (
    "회장님, 12/23 12:41 추가 지시대로 2F에 뮤즈2를 추가하고 v59로 배포했습니다. "
    "기존 뮤즈는 뮤즈1(홀수 번호 전담), 새로 합류한 뮤즈2는 짝수 번호 전담으로 인스타그램·쓰레드를 나눠 맡습니다. "
    "인스타 팔로우는 하루 10건 제한(계정별)이라 각자 10건씩 합산 하루 20건까지, "
    "노션 「🎨 뮤즈 전용 · 인스타·쓰레드 응모 작업실」 선점표로 같은 이벤트를 두 사람이 겹쳐 잡지 않게 관리하도록 적어 뒀습니다. "
    "이제 5개 층 15명 체제(5F 2 · 4F 2 · 3F 2 · 2F 5 · 1F 4)입니다. "
    "응모 누적은 4,606건(2F 3,928 · 1F 516 · 본체 162) · 오늘 14건(피사원 04·06시) · 뮤즈1 0 · 뮤즈2 0(대기 27건), "
    "당첨 17건 · 수령 7건 · 기대수익 127,000원으로 변동 없습니다."
)
d["reports"].insert(0, {"at": "12:41", "from": "p1", "to": "captain",
                        "tag": "12/23 12:41 뮤즈2 2F 추가 · 뮤즈1·뮤즈2 분담 · v59 배포", "text": report_text})
d["feed"].insert(0, {
    "tag": "12/23 12:41 뮤즈2 2F 추가 · 뮤즈1·뮤즈2 분담 · v59 배포",
    "text": "12/23 12:41 v59 — 뮤즈 → 뮤즈1(홀수 번호) + 뮤즈2(짝수 번호) 2F 5인 체제 · 5개 층 15명(5F 2 · 4F 2 · 3F 2 · 2F 5 · 1F 4). "
            "인스타그램·쓰레드 2인 분담 · 인스타 팔로우 하루 10건 제한(계정별) · 노션 선점표로 중복 방지. "
            "누적 4,606건(2F 3,928 · 1F 516 · 본체 162) · 오늘 14건 · 뮤즈1 0 · 뮤즈2 0 · 당첨 17건 · 수령 7건."
})
d["alerts"].insert(0, {
    "id": "al_v59_20261223", "tag": "뮤즈2 합류",
    "title": "12/23 12:41 v59 — 뮤즈2 2F 추가 · 뮤즈1·뮤즈2 인스타·쓰레드 분담 · 15명 체제",
    "body": "기존 뮤즈 → 뮤즈1(홀수 번호 전담), 뮤즈2 신규 추가(짝수 번호 전담) — 2F 5인(피주임·피사원·피인턴·뮤즈1·뮤즈2) · "
            "총 15명(5F 2 · 4F 2 · 3F 2 · 2F 5 · 1F 4). 인스타 팔로우 하루 10건 제한(계정별) → 하루 합산 20건 · "
            "노션 「🎨 뮤즈 전용 · 인스타·쓰레드 응모 작업실」 선점표로 겹치지 않게 관리 · 대기 27건. "
            "누적 4,606건 · 오늘 14건 · 당첨 17건 · 수령 7건 유지.",
    "priority": "normal"
})

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html ----
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
def rep(old, new, count=1):
    global s
    assert old in s, "missing: " + old[:80]
    s = s.replace(old, new, count)

rep("바이코 AI 오피스 v58", "바이코 AI 오피스 v59")
assert s.count("?v=58") == 7
s = s.replace("?v=58", "?v=59")
rep("피인턴·뮤즈·키노예1·키노예2·키노예3·버드가 움직이는", "피인턴·뮤즈1·뮤즈2·키노예1·키노예2·키노예3·버드가 움직이는")
rep('<span class="chip" id="onCount">👥 14명 ON</span>', '<span class="chip" id="onCount">👥 15명 ON</span>')
rep("피인턴 · 뮤즈 · 키노예1 · 키노예2 · 키노예3 · 버드", "피인턴 · 뮤즈1 · 뮤즈2 · 키노예1 · 키노예2 · 키노예3 · 버드")
rep('<span id="botCount">14</span>명', '<span id="botCount">15</span>명')
rep(
    "2F 작업장은 4인 체제(12/23 12:33 개편) —",
    "2F 작업장은 5인 체제(12/23 12:33 역할 개편 + 12:41 뮤즈2 추가) —",
)
rep(
    "뮤즈는 인스타그램·쓰레드(Threads) 응모를 전담합니다.",
    "뮤즈1·뮤즈2는 인스타그램·쓰레드(Threads) 응모를 홀수/짝수 번호로 나눠 전담하며(인스타 팔로우 하루 10건 제한 · 계정별 · 노션 선점표로 중복 방지), 합산 하루 팔로우 20건까지 진행합니다.",
)
rep("피인턴 &gt; 뮤즈 · 키노예1·2·3 · 버드(네이버 AI · 1F)", "피인턴 &gt; 뮤즈1 · 뮤즈2 · 키노예1·2·3 · 버드(네이버 AI · 1F)")
rep(
    'id="entryGoalNote">🎯 12/23 12:33 기준 — 누적 4,606건 = 2F 3,928건(피주임 651 · 피사원 1,699 · 피인턴 1,578 · 뮤즈 0) + 1F 516건(키노예1 150 · 키노예2 91 · 키노예3 205 · 버드 70) + 본체 162건. 12/23 12:33 역할 개편: 2F 4인(',
    'id="entryGoalNote">🎯 12/23 12:41 기준 — 누적 4,606건 = 2F 3,928건(피주임 651 · 피사원 1,699 · 피인턴 1,578 · 뮤즈1 0 · 뮤즈2 0) + 1F 516건(키노예1 150 · 키노예2 91 · 키노예3 205 · 버드 70) + 본체 162건. 12/23 12:33 역할 개편 + 12:41 뮤즈2 추가: 2F 5인(',
)
rep(
    "뮤즈 — 인스타그램·쓰레드(Threads) 전담 · 12/23 합류 · 대기 27건), 1F 4인",
    "뮤즈1·뮤즈2 — 인스타그램·쓰레드(Threads) 2인 분담(홀수/짝수 번호 · 인스타 팔로우 하루 10건 제한 · 계정별 · 합산 20건) · 12/23 합류 · 대기 27건 · 겹치지 않게 선점 관리), 1F 4인",
)
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert "?v=58" in m and "14명" in m
m = m.replace("?v=58", "?v=59").replace("14명", "15명")
man.write_text(m, encoding="utf-8")
json.loads(m)

print("data.json v59 갱신 완료 — team", len(d["team"]), "명 · 2F", f2["agents"], "· 누적", e["total"])
