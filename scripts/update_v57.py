#!/usr/bin/env python3
"""v57 — 2026-12-23 11:15 17번째 당첨 기록 반영 (아누아 글로우밤 스페셜키트)
X @anua_kr 「아누아 글로우밤 스페셜키트」 (12/21 응모 · 5명 추첨)
12/22 당첨 발표에 @byeco86_jay 명시 · 12/22 11:07 발송 정보 요청 DM 수신
회신 마감 2026-12-27(일) 23:59 · 피인턴(@5ho7)에 제이 님 대리 회신 승인 전달 완료(발송 진행 중 · 수령 대기)
누적 응모 4,606건 유지 · 당첨 16 → 17건 (17/4,606 = 0.37%) · 기대수익 127,000원 유지(정가 미확정) · 수령 7건 유지
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

d["version"] = "v57"
d["updatedAt"] = "2026-12-23 11:15"

# ---- 당첨 확인(오늘) 카운트 ----
a = d["stats"]["awards"]
old_awards_note = a["note"]
assert old_awards_note.startswith("12/23 04:00 확인 신규 당첨 0건(누적 16건 유지) · ")
a["today"] = 1
a["note"] = (
    "12/23 11:15 기준 신규 당첨 1건(누적 17건) — X @anua_kr 「아누아 글로우밤 스페셜키트」"
    "(12/21 응모 · 5명 추첨 · 12/22 당첨 발표에 @byeco86_jay 명시 · 12/22 11:07 제품 발송용 정보 회신 요청 DM 수신 · "
    "회신 마감 2026-12-27(일) 23:59 · 피인턴 @5ho7에 제이 님 대리 회신 승인 전달 완료 · 발송 진행 중 · 수령 대기). "
    + old_awards_note[len("12/23 04:00 확인 신규 당첨 0건(누적 16건 유지) · "):].replace(
        "누적 당첨 16건 · 수령 7건.", "누적 당첨 17건 · 수령 7건."
    )
)
assert "누적 당첨 17건 · 수령 7건." in a["note"]

# ---- 당첨·수령 추적 ----
t = d["stats"]["tracking"]
old_tracking_note = t["note"]
t["resultChecked"] = 17
t["wins"] = 17
t["winRate"] = round(t["wins"] / t["entered"] * 100, 2)  # 17 / 4,606 = 0.37%
t["expectedValue"] = 127000
t["received"] = 7

note = old_tracking_note
assert note.startswith("12/23 07:30 기준 누적 4,606건(2F 3,928 · 본체 162 · 1F 516) 중 16건 당첨(0.35%).")
note = note.replace(
    "12/23 07:30 기준 누적 4,606건(2F 3,928 · 본체 162 · 1F 516) 중 16건 당첨(0.35%).",
    "12/23 11:15 기준 누적 4,606건(2F 3,928 · 본체 162 · 1F 516) 중 17건 당첨(0.37%).",
    1,
)
anchor = "문의 042-716-5096). "
assert anchor in note
note = note.replace(
    anchor,
    anchor
    + "X @anua_kr 「아누아 글로우밤 스페셜키트」(12/21 응모 · 5명 추첨 · 12/22 당첨 발표에 @byeco86_jay 명시 · "
    "12/22 11:07 제품 발송용 정보 회신 요청 DM 수신 · 회신 마감 2026-12-27(일) 23:59 · "
    "피인턴(@5ho7)에 제이 님 대리 회신 승인 전달 완료 · 발송 진행 중 · 수령 대기 · 정가 미확정으로 기대수익 미합산). ",
    1,
)
note = note.rstrip() + " 아누아 키트는 정가가 확정되지 않아 기대수익 127,000원에 더하지 않았고, 배송 대기 전이라 수령은 7건 그대로입니다."
t["note"] = note

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- 버전 표기 파일 (index.html · manifest.json) ----
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
assert "?v=56" in s and "바이코 AI 오피스 v56" in s
s = s.replace("?v=56", "?v=57").replace("바이코 AI 오피스 v56", "바이코 AI 오피스 v57")
idx.write_text(s, encoding="utf-8")

man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert "?v=56" in m
m = m.replace("?v=56", "?v=57")
man.write_text(m, encoding="utf-8")
json.loads(m)  # valid JSON check

print("data.json v57 갱신 완료 — 누적", t["entered"], "· 당첨", t["wins"], "· 당첨률", t["winRate"],
      "% · 기대수익", t["expectedValue"], "· 수령", t["received"])
