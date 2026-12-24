#!/usr/bin/env python3
"""v60c — 2026-12-24 16:45 제이 님 직접 정정 (당첨 목록 1건 제외 · 1건 추가 · 수령 완료 반영)

- 제외: 세븐일레븐 5,000원 교환권(12/17) — 신한 슈퍼SOL 예금토큰 사전신청 건 · 제이 님 확인 결과 제외
- 추가: [전국편의점금액권] 전국 편의점 금액권 1만원권
  (컬쳐랜드 · Send[B] · CU/GS25/세븐일레븐/이마트24 · 유효기간 ~2027/02/16 · 12/24 사용자 쿠폰 이미지 직접 확인)
  → 쿠폰 이미지 보유 확인으로 '수령 완료' 반영 (바코드 번호는 기록하지 않음)
- 수치: wins 19 유지 · resultChecked 19 · winRate 0.39% 유지 · received 8→9
  · expectedValue 169,000 → 174,000원 (-5,000 +10,000)
- 캐시 토큰 ?v=60b → ?v=60c (index.html 7곳 · manifest.json 2곳 · 푸터 v60c)
- seed.js 재생성(data.json과 정확히 일치) · README v60c 기록
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60b", d["version"]
d["version"] = "v60c"
d["updatedAt"] = "2026-12-24 16:45"

OLD_ITEM = "세븐일레븐 5,000원 교환권(12/17 당첨)"
NEW_ITEM_NAME = (
    "[전국편의점금액권] 전국 편의점 금액권 1만원권 "
    "(컬쳐랜드 · Send[B] · CU/GS25/세븐일레븐/이마트24 · 유효기간 ~2027/02/16)"
)
NEW_ITEM = NEW_ITEM_NAME + "(12/24 사용자 쿠폰 이미지 직접 확인 · 수령 완료 · 정가 10,000원 기대수익 합산)"

t = d["stats"]["tracking"]
a = d["stats"]["awards"]

# ---- tracking.note ----------------------------------------------------------
tn = t["note"]
old_head = "12/24 15:58 기준 누적 4,882건(2F 4,184 · B1F 536 · 본체 162) 중 19건 당첨(0.39%)."
assert tn.startswith(old_head), tn[:100]
tn = tn.replace(
    old_head,
    "12/24 16:45 기준 누적 4,882건(2F 4,184 · B1F 536 · 본체 162) 중 19건 당첨(0.39%).",
    1,
)

assert tn.count(OLD_ITEM) == 1
tn = tn.replace(OLD_ITEM, NEW_ITEM, 1)

assert "실제 수령은 8건이고 " in tn
tn = tn.replace("실제 수령은 8건이고 ", "실제 수령은 9건이고 ", 1)

old_value = (
    "기대수익 169,000원은 기존 115,000원에 커피권 4건 × 약 3,000원 = 약 12,000원(사용자 보고 기준)과 "
    "톤28 새벽크림 공식 정가 42,000원(톤28 공식몰 정상가 50g 1개 42,000원 · 2개 84,000원)을 합산한 금액입니다"
)
new_value = (
    "기대수익 174,000원은 기존 115,000원에서 12/17 신한 슈퍼SOL 예금토큰 사전신청 교환권 5,000원을 빼고"
    "(제이 님 확인 결과 당첨 목록에서 제외), 12/24 사용자 쿠폰 이미지로 확인된 "
    "[전국편의점금액권] 전국 편의점 금액권 1만원권 10,000원을 더한 뒤, "
    "커피권 4건 × 약 3,000원 = 약 12,000원(사용자 보고 기준)과 "
    "톤28 새벽크림 공식 정가 42,000원(톤28 공식몰 정상가 50g 1개 42,000원 · 2개 84,000원)을 합산한 금액입니다"
)
assert old_value in tn
tn = tn.replace(old_value, new_value, 1)

old_book = "「한글로 5개국어 물려준 엄마이야기」 도서도 정가가 미확인이라 기대수익에 더하지 않았고, 5호 님 실물 수령을 확인해 수령 8건에 포함했습니다."
new_book = "「한글로 5개국어 물려준 엄마이야기」 도서도 정가가 미확인이라 기대수익에 더하지 않았고, 5호 님 실물 수령을 확인해 수령에 포함했습니다."
assert old_book in tn
tn = tn.replace(old_book, new_book, 1)

old_ton = "톤28 새벽크림은 공식몰 정상가 42,000원을 기대수익에 더했고, 12/24 15:59 KST 배송지 DM 발송 완료 · 배송 대기 중이라 수령은 8건 그대로입니다."
new_ton = "톤28 새벽크림은 공식몰 정상가 42,000원을 기대수익에 더했고, 12/24 15:59 KST 배송지 DM 발송 완료 · 배송 대기 중이라 수령에는 더하지 않았습니다."
assert old_ton in tn
tn = tn.replace(old_ton, new_ton, 1)

old_tail = "12/24 15:58 v60b — X @dddd_9999_ 「톤28 해남 404 펩타시카 새벽크림」 19번째 당첨 반영."
new_tail = (
    "전국 편의점 금액권 1만 원권은 12/24 사용자 쿠폰 이미지 직접 확인으로 수령 9건에 포함했고, "
    "정가 10,000원을 기대수익에 더했습니다. "
    "12/24 15:58 v60b — X @dddd_9999_ 「톤28 해남 404 펩타시카 새벽크림」 19번째 당첨 반영. "
    "12/24 16:45 v60c — 12/17 5,000원 교환권 제외 · "
    "[전국편의점금액권] 전국 편의점 금액권 1만원권 추가(12/24 사용자 직접 확인 · 수령 완료) · "
    "당첨 19건 유지 · 수령 8→9건 · 기대수익 174,000원."
)
assert old_tail in tn
tn = tn.replace(old_tail, new_tail, 1)

t["note"] = tn

# ---- 수치 -------------------------------------------------------------------
t["wins"] = 19
t["resultChecked"] = 19
t["winRate"] = round(t["wins"] / t["entered"] * 100, 2)  # 19 / 4,882 = 0.39%
t["expectedValue"] = 174000
t["received"] = 9

assert t["entered"] == 4882 and t["wins"] == 19 and t["winRate"] == 0.39
assert t["received"] == 9 and t["expectedValue"] == 174000
assert OLD_ITEM not in t["note"] and "세븐일레븐 5,000원 교환권" not in t["note"]
assert NEW_ITEM_NAME in t["note"] and "수령 9건" in t["note"] and "174,000원" in t["note"]

# ---- awards.note ------------------------------------------------------------
an = a["note"]
corr = (
    "12/24 16:45 제이 정정 — 12/17 5,000원 교환권(신한 슈퍼SOL 예금토큰 사전신청 분) 제외 · "
    + NEW_ITEM_NAME
    + "(12/24 사용자 쿠폰 이미지 직접 확인 · 수령 완료 · 정가 10,000원) 추가 · "
    "누적 당첨 19건 유지 · 수령 9건 · 기대수익 174,000원. "
)
assert "누적 당첨 19건 · 수령 8건." in an
an = an.replace("누적 당첨 19건 · 수령 8건.", "누적 당첨 19건 · 수령 9건.", 1)
an = corr + an
a["note"] = an
assert OLD_ITEM not in a["note"] and "누적 당첨 19건 · 수령 9건." in a["note"]
assert NEW_ITEM_NAME in a["note"] and "174,000원" in a["note"]

# ---- 5F 피비서 상태 줄 -------------------------------------------------------
f5 = next(f for f in d["floors"] if f["id"] == "5")
assert "[12/24 15:58] v60b 배포" in f5["line"] and f5["line"].endswith("누적 4,882건 · 당첨 19건"), f5["line"]
f5["line"] = (
    f5["line"]
    .replace("[12/24 15:58] v60b 배포", "[12/24 16:45] v60c 배포")
    + " · 수령 9건"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html -------------------------------------------------------------
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
assert s.count("?v=60b") == 7, s.count("?v=60b")
s = s.replace("?v=60b", "?v=60c")
assert "바이코 AI 오피스 v60b" in s
s = s.replace("바이코 AI 오피스 v60b", "바이코 AI 오피스 v60c")

old_note = (
    "당첨 19건(「한글로 5개국어 물려준 엄마이야기」 도서 · 「톤28 해남 404 펩타시카 새벽크림」 포함) · 수령 8건."
)
new_note = (
    "당첨 19건(「한글로 5개국어 물려준 엄마이야기」 도서 · 「톤28 해남 404 펩타시카 새벽크림」 · "
    "[전국편의점금액권] 전국 편의점 금액권 1만원권 포함) · 수령 9건."
)
assert old_note in s
s = s.replace(old_note, new_note, 1)
assert OLD_ITEM not in s
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----------------------------------------------------------
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert m.count("?v=60b") == 2, m.count("?v=60b")
m = m.replace("?v=60b", "?v=60c")
json.loads(m)
man.write_text(m, encoding="utf-8")

# ---- README.md --------------------------------------------------------------
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
anchor = "- **v60b (12/24 15:58 19번째 당첨)**"
pos = r.find(anchor)
assert pos >= 0
line_end = r.find("\n", pos)
assert line_end > 0
v60c_note = (
    "\n- **v60c (12/24 16:45 당첨 정정)** — 제이 님 직접 정정으로 12/17 5,000원 교환권"
    "(신한 슈퍼SOL 예금토큰 사전신청 분)을 제외하고 **`[전국편의점금액권] 전국 편의점 금액권 1만원권`**"
    "(컬쳐랜드 · Send[B] · CU/GS25/세븐일레븐/이마트24 · 유효기간 ~2027/02/16 · 12/24 사용자 쿠폰 이미지 직접 확인)을 추가했습니다. "
    "`wins` **19 유지**(-1 +1) · `resultChecked` 19 · 당첨률 0.39% · `received` 8→**9**(쿠폰 이미지 보유 확인 · 바코드 번호는 기록하지 않음) · "
    "`expectedValue` 169,000→**174,000원**(-5,000 +10,000). 캐시 토큰 `?v=60c`."
)
r = r[:line_end] + v60c_note + r[line_end:]
rd.write_text(r, encoding="utf-8")

print(
    "data.json v60c 갱신 완료 — 누적", t["entered"], "· 당첨", t["wins"],
    "· 당첨률", t["winRate"], "% · 기대수익", t["expectedValue"], "· 수령", t["received"],
)
