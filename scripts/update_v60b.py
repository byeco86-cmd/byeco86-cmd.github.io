#!/usr/bin/env python3
"""v60b — 2026-12-24 15:58 X(@byeco86_jay) 19번째 당첨 반영 (톤28 해남 404 펩타시카 새벽크림)

X @dddd_9999_ (두두) · @toun28_official 협찬 「톤28 해남 404 펩타시카 새벽크림」
(12/17 RT 이벤트 · 2명 추첨 · 12/24 15:50경 멘션 알림 당첨 확인 · @byeco86_jay)
배송지 DM 발송 승인 완료 · 피인턴(@5ho7) 발송 진행 중 · 배송 대기

공식몰 정상가 42,000원(톤28 공식몰 [1+1] 50g 정상가 2개 84,000원 → 1개 42,000원 기준)
→ 기대수익 127,000 → 169,000원
누적 응모 4,882건 유지 · 당첨 18 → 19건 (19 / 4,882 = 0.39%) · 수령 8건 유지
참고: 아누아 글로우밤(@anua_kr) 12/24 09:57 '배송지 취합 후 차주 내 발송' 회신 메모 최신화
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60a"
d["version"] = "v60b"
d["updatedAt"] = "2026-12-24 15:58"

TON28 = (
    "X @dddd_9999_ (두두) 「톤28 해남 404 펩타시카 새벽크림」"
    "(@toun28_official 협찬 · 12/17 RT 이벤트 · 2명 추첨 · 12/24 15:50경 멘션 알림 당첨 확인 · "
    "@byeco86_jay · 배송지 DM 발송 승인 완료 · 피인턴(@5ho7) 발송 진행 중 · 배송 대기 · "
    "공식몰 정상가 42,000원 기대수익 합산 · 19번째 당첨)"
)
ANUA_MEMO = "12/24 09:57 @anua_kr '배송지 취합 후 차주 내 발송' 회신 · 발송 대기"

# ---- 오늘 당첨 확인(awards) ----
a = d["stats"]["awards"]
old_an = a["note"]
header = "12/24 07:53 기준 신규 당첨 1건(누적 18건) — "
assert old_an.startswith(header), old_an[:80]
body = old_an[len(header):]
assert body.startswith("「한글로 5개국어 물려준 엄마이야기」"), body[:60]

old_anua_frag = "피인턴 @5ho7에 제이 님 대리 회신 승인 전달 완료 · 발송 진행 중 · 수령 대기)"
assert old_anua_frag in body
body = body.replace(
    old_anua_frag,
    "피인턴 @5ho7에 제이 님 대리 회신 승인 전달 완료 · " + ANUA_MEMO + " · 수령 대기)",
    1,
)
assert "누적 당첨 18건 · 수령 8건." in body
body = body.replace("누적 당첨 18건 · 수령 8건.", "누적 당첨 19건 · 수령 8건.", 1)
assert "). 직전 기록: X @anua_kr" in body
body = body.replace("). 직전 기록: X @anua_kr", "). 그 이전 기록: X @anua_kr", 1)
a["today"] = 2
a["note"] = "12/24 15:58 기준 신규 당첨 2건(누적 19건) — " + TON28 + ". 직전 기록: " + body
assert "누적 당첨 19건 · 수령 8건." in a["note"]
assert "톤28 해남 404 펩타시카 새벽크림" in a["note"] and "09:57" in a["note"]

# ---- 당첨·수령 추적(tracking) ----
t = d["stats"]["tracking"]
old_tn = t["note"]
old_head = "12/24 07:53 기준 누적 4,882건(2F 4,184 · B1F 536 · 본체 162) 중 18건 당첨(0.37%). "
assert old_tn.startswith(old_head), old_tn[:80]
tn = old_tn.replace(
    old_head,
    "12/24 15:58 기준 누적 4,882건(2F 4,184 · B1F 536 · 본체 162) 중 19건 당첨(0.39%). ",
    1,
)

old_anua_list = (
    "피인턴(@5ho7)에 제이 님 대리 회신 승인 전달 완료 · 발송 진행 중 · 수령 대기 · "
    "정가 미확정으로 기대수익 미합산)"
)
assert old_anua_list in tn
tn = tn.replace(
    old_anua_list,
    "피인턴(@5ho7)에 제이 님 대리 회신 승인 전달 완료 · " + ANUA_MEMO + " · 수령 대기 · "
    "정가 미확정으로 기대수익 미합산)",
    1,
)

book_anchor = "12/24 07:53 제이 승인으로 18번째 당첨·수령 반영 · 정가 미확인으로 기대수익 미합산)."
assert book_anchor in tn
tn = tn.replace(book_anchor, book_anchor + " " + TON28 + ".", 1)

old_tail = (
    "실제 수령은 8건이고 문구전은 일정이 맞지 않아 패스, 꽃차 키트는 배송 대기, 중구청 네이버페이는 쿠폰 등록 대기이며 "
    "커피권 4건은 수령/사용 완료 여부가 확인되지 않았습니다. "
    "기대수익 127,000원은 기존 115,000원에 커피권 4건 × 약 3,000원 = 약 12,000원 사용자 보고 기준 합산한 금액입니다"
    "(꽃차 키트 정가는 확인되지 않아 중구청 20,000원만 더했고, 대전TV 경품도 품목이 확정되지 않아 더하지 않았습니다). "
    "아누아 키트는 정가가 확정되지 않아 기대수익 127,000원에 더하지 않았고, 배송 대기 전이라 수령은 그대로입니다. "
    "「한글로 5개국어 물려준 엄마이야기」 도서도 정가가 미확인이라 기대수익 127,000원에 더하지 않았고, "
    "5호 님 실물 수령을 확인해 수령 8건에 포함했습니다. "
    "12/24 07:53 6F~B1F 7개 층 19명 체제(v60) + 「한글로 5개국어 물려준 엄마이야기」 18번째 당첨·수령 반영."
)
assert old_tail in tn, tn[-300:]
new_tail = (
    "실제 수령은 8건이고 문구전은 일정이 맞지 않아 패스, 꽃차 키트는 배송 대기, 중구청 네이버페이는 쿠폰 등록 대기이며 "
    "커피권 4건은 수령/사용 완료 여부가 확인되지 않았습니다. "
    "기대수익 169,000원은 기존 115,000원에 커피권 4건 × 약 3,000원 = 약 12,000원(사용자 보고 기준)과 "
    "톤28 새벽크림 공식 정가 42,000원(톤28 공식몰 정상가 50g 1개 42,000원 · 2개 84,000원)을 합산한 금액입니다"
    "(꽃차 키트 정가는 확인되지 않아 중구청 20,000원만 더했고, 대전TV 경품도 품목이 확정되지 않아 더하지 않았습니다). "
    "아누아 키트는 정가가 확정되지 않아 기대수익에 더하지 않았고, " + ANUA_MEMO + " 중이라 수령은 그대로입니다. "
    "「한글로 5개국어 물려준 엄마이야기」 도서도 정가가 미확인이라 기대수익에 더하지 않았고, "
    "5호 님 실물 수령을 확인해 수령 8건에 포함했습니다. "
    "톤28 새벽크림은 공식몰 정상가 42,000원을 기대수익에 더했고, 배송 대기 전이라 수령은 8건 그대로입니다. "
    "12/24 15:58 v60b — X @dddd_9999_ 「톤28 해남 404 펩타시카 새벽크림」 19번째 당첨 반영."
)
tn = tn.replace(old_tail, new_tail, 1)
assert "19건 당첨(0.39%)" in tn and "169,000원" in tn and "톤28" in tn and "09:57" in tn
t["note"] = tn
t["resultChecked"] = 19
t["wins"] = 19
t["winRate"] = round(t["wins"] / t["entered"] * 100, 2)  # 19 / 4,882 = 0.39%
t["expectedValue"] = 169000
# received = 8 유지 (배송 대기)
assert t["received"] == 8

# ---- 5F 층 상태 줄의 당첨 수치도 최신화 ----
f5 = next(f for f in d["floors"] if f["id"] == "5")
assert f5["line"].endswith("누적 4,882건 · 당첨 18건"), f5["line"]
f5["line"] = f5["line"].replace("[12/24 07:45] v60 배포", "[12/24 15:58] v60b 배포").replace(
    "누적 4,882건 · 당첨 18건", "누적 4,882건 · 당첨 19건"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html ----
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
assert s.count("?v=60a") == 7, s.count("?v=60a")
s = s.replace("?v=60a", "?v=60b")
assert "바이코 AI 오피스 v60a" in s
s = s.replace("바이코 AI 오피스 v60a", "바이코 AI 오피스 v60b")
old_note = "당첨 18건(「한글로 5개국어 물려준 엄마이야기」 도서 포함) · 수령 8건."
assert old_note in s
s = s.replace(
    old_note,
    "당첨 19건(「한글로 5개국어 물려준 엄마이야기」 도서 · 「톤28 해남 404 펩타시카 새벽크림」 포함) · 수령 8건.",
    1,
)
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert m.count("?v=60a") == 2
m = m.replace("?v=60a", "?v=60b")
man.write_text(m, encoding="utf-8")
json.loads(m)

# ---- README.md ----
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
anchor = "- **v60a (12/24 08:00 시간대 변경 · 08:01 피인턴 게임 루틴 확정)**"
pos = r.find(anchor)
assert pos >= 0
line_end = r.find("\n", pos)
assert line_end > 0
v60b_note = (
    "\n- **v60b (12/24 15:58 19번째 당첨)** — X `@dddd_9999_` (두두) 「톤28 해남 404 펩타시카 새벽크림」"
    "(`@toun28_official` 협찬 · 12/17 RT 이벤트 · 2명 추첨 · 배송지 DM 발송 승인 · 피인턴 `@5ho7` 발송 진행 중 · 배송 대기). "
    "`wins` 18→**19**, `resultChecked` 19, `received` 8 유지, 공식몰 정상가 42,000원(50g 1개) 반영으로 "
    "`expectedValue` 127,000→**169,000원**, 당첨률 0.39%. 아누아(`@anua_kr`) 12/24 09:57 '배송지 취합 후 차주 내 발송' 회신 메모 최신화. "
    "캐시 토큰 `?v=60b`."
)
r = r[:line_end] + v60b_note + r[line_end:]
rd.write_text(r, encoding="utf-8")

print(
    "data.json v60b 갱신 완료 — 누적", t["entered"], "· 당첨", t["wins"],
    "· 당첨률", t["winRate"], "% · 기대수익", t["expectedValue"], "· 수령", t["received"],
    "· awards.today", a["today"],
)
