#!/usr/bin/env python3
"""v60d — 2026-12-25 20:05 제이 님 실물 사진 확인 · 신규 당첨 2건(수령 완료) 반영

1) 20번째 당첨 — KBS 대하드라마 「문무」 명대사 이벤트 (forms.gle/RtkZeZ9YYn7qhBYK7)
   옥스포드(OXFORD) × KBS 대하드라마 「문무」 피규어 블록 (8Y+ · MADE IN KOREA)
   등기번호 6155-6050-05422 (한국방송공사우편취급국 접수 → 2026-12-25 06:55 과천우체국 비대면 배달완료
   → 20:03 사용자 실물 사진 확인) · 수령 완료 · 특별 제작 굿즈로 정가 미확인 → 기대수익 미합산
2) 21번째 당첨 — 국가유산청 2027 정미년 달력 이벤트 (정확한 응모 회차 미확인)
   2027 丁未年 벽걸이 달력 「고궁의 사계」 (국가유산청)
   2026-12-25 20:03 사용자 실물 사진 확인 · 수령 완료 · 기관 비매품으로 정가 미확인 → 기대수익 미합산

- 수치: wins 19→21 · resultChecked 19→21 · winRate 0.39→0.43% (21 / 4,882) · received 9→11
  · expectedValue 174,000원 유지
- 캐시 토큰 ?v=60c → ?v=60d (index.html 7곳 · manifest.json 2곳 · 푸터 v60d)
- seed.js 재생성(data.json과 정확히 일치) · README v60d 기록
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60c", d["version"]
d["version"] = "v60d"
d["updatedAt"] = "2026-12-25 20:05"

WIN20 = (
    "KBS 대하드라마 「문무」 명대사 이벤트(forms.gle/RtkZeZ9YYn7qhBYK7) · "
    "옥스포드(OXFORD) × KBS 대하드라마 「문무」 피규어 블록(8Y+ · MADE IN KOREA · "
    "등기번호 6155-6050-05422 · 한국방송공사우편취급국 접수 → 2026-12-25 06:55 과천우체국 비대면 배달완료 → "
    "20:03 사용자 실물 사진 확인 · 수령 완료 · 특별 제작 굿즈로 정가 미확인 · 기대수익 미합산 · 20번째 당첨)"
)
WIN21 = (
    "국가유산청 2027 정미년 달력 이벤트(정확한 응모 회차 미확인 · "
    "2027 丁未年 벽걸이 달력 「고궁의 사계」 · 국가유산청 · "
    "2026-12-25 20:03 사용자 실물 사진 확인 · 수령 완료 · 기관 비매품으로 정가 미확인 · "
    "기대수익 미합산 · 21번째 당첨)"
)
NEW_WINS = WIN20 + " · " + WIN21

t = d["stats"]["tracking"]
a = d["stats"]["awards"]

# ---- tracking.note -----------------------------------------------------------
tn = t["note"]
old_head = "12/24 16:45 기준 누적 4,882건(2F 4,184 · B1F 536 · 본체 162) 중 19건 당첨(0.39%)."
assert tn.startswith(old_head), tn[:100]
tn = tn.replace(
    old_head,
    "12/25 20:05 기준 누적 4,882건(2F 4,184 · B1F 536 · 본체 162) 중 21건 당첨(0.43%).",
    1,
)

# 당첨 목록 끝(19번째 톤28)에 20·21번째 두 건 추가
list_anchor = "공식몰 정상가 42,000원 기대수익 합산 · 19번째 당첨). "
assert tn.count(list_anchor) == 1
tn = tn.replace(list_anchor, "공식몰 정상가 42,000원 기대수익 합산 · 19번째 당첨). " + NEW_WINS + ". ", 1)

# 수령 건수 9 → 11
assert "실제 수령은 9건이고 " in tn
tn = tn.replace("실제 수령은 9건이고 ", "실제 수령은 11건이고 ", 1)

# 금액권 문장의 '수령 9건' 표현 정리
old_conv = "전국 편의점 금액권 1만 원권은 12/24 사용자 쿠폰 이미지 직접 확인으로 수령 9건에 포함했고, 정가 10,000원을 기대수익에 더했습니다."
new_conv = (
    "전국 편의점 금액권 1만 원권은 12/24 사용자 쿠폰 이미지 직접 확인으로 수령에 포함했고, 정가 10,000원을 기대수익에 더했습니다. "
    "20번째 문무 피규어 블록과 21번째 국가유산청 2027 달력 「고궁의 사계」는 12/25 20:03 사용자 실물 사진으로 수령을 확인해 "
    "수령 11건에 포함했고, 둘 다 정가가 미확인(특별 제작 굿즈 · 기관 비매품)이라 기대수익 174,000원에는 더하지 않았습니다."
)
assert old_conv in tn
tn = tn.replace(old_conv, new_conv, 1)

old_tail = (
    "12/24 16:45 v60c — 12/17 5,000원 교환권 제외 · [전국편의점금액권] 전국 편의점 금액권 1만원권 추가"
    "(12/24 사용자 직접 확인 · 수령 완료) · 당첨 19건 유지 · 수령 8→9건 · 기대수익 174,000원."
)
assert tn.endswith(old_tail), tn[-200:]
tn = tn + (
    " 12/25 20:05 v60d — KBS 대하드라마 「문무」 명대사 이벤트 옥스포드(OXFORD) × KBS 「문무」 피규어 블록"
    "(등기번호 6155-6050-05422 · 12/25 06:55 과천우체국 비대면 배달완료 · 20:03 사용자 실물 사진 확인) · "
    "국가유산청 2027 정미년 달력 「고궁의 사계」(20:03 사용자 실물 사진 확인) 2건 수령 완료 반영 · "
    "당첨 19→21건 · 수령 9→11건 · 기대수익 174,000원 유지(정가 미확인)."
)
t["note"] = tn

# ---- 수치 -------------------------------------------------------------------
t["wins"] = 21
t["resultChecked"] = 21
t["winRate"] = round(t["wins"] / t["entered"] * 100, 2)  # 21 / 4,882 = 0.43%
t["expectedValue"] = 174000
t["received"] = 11

assert t["entered"] == 4882 and t["wins"] == 21 and t["winRate"] == 0.43
assert t["received"] == 11 and t["expectedValue"] == 174000
assert "21건 당첨(0.43%)" in t["note"] and "수령 11건" in t["note"] and "20번째" in t["note"] and "21번째" in t["note"]
assert "실제 수령은 9건" not in t["note"] and "수령 9건" not in t["note"]

# ---- awards.note ------------------------------------------------------------
an = a["note"]
corr = (
    "12/25 20:05 제이 실물 사진 확인 — "
    + WIN20 + " · " + WIN21 +
    " · 누적 당첨 21건 · 수령 11건 · 기대수익 174,000원. "
)
assert "누적 당첨 19건 · 수령 9건." in an
an = an.replace("누적 당첨 19건 · 수령 9건.", "누적 당첨 21건 · 수령 11건.", 1)
an = corr + an
a["note"] = an
a["today"] = 2
assert "누적 당첨 21건 · 수령 11건." in a["note"]
assert "문무" in a["note"] and "고궁의 사계" in a["note"] and "174,000원" in a["note"]

# ---- 5F 피비서 상태 줄 -------------------------------------------------------
f5 = next(f for f in d["floors"] if f["id"] == "5")
old_line = "피비서 · [12/24 16:45] v60c 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · 누적 4,882건 · 당첨 19건 · 수령 9건"
assert f5["line"] == old_line, f5["line"]
f5["line"] = (
    "피비서 · [12/25 20:05] v60d 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 21건 · 수령 11건"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html -------------------------------------------------------------
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
assert s.count("?v=60c") == 7, s.count("?v=60c")
s = s.replace("?v=60c", "?v=60d")
assert "바이코 AI 오피스 v60c" in s
s = s.replace("바이코 AI 오피스 v60c", "바이코 AI 오피스 v60d")

old_note = (
    "당첨 19건(「한글로 5개국어 물려준 엄마이야기」 도서 · 「톤28 해남 404 펩타시카 새벽크림」 · "
    "[전국편의점금액권] 전국 편의점 금액권 1만원권 포함) · 수령 9건."
)
new_note = (
    "당첨 21건(「한글로 5개국어 물려준 엄마이야기」 도서 · 「톤28 해남 404 펩타시카 새벽크림」 · "
    "[전국편의점금액권] 전국 편의점 금액권 1만원권 · 옥스포드(OXFORD) × KBS 「문무」 피규어 블록 · "
    "국가유산청 2027 달력 「고궁의 사계」 포함) · 수령 11건."
)
assert old_note in s
s = s.replace(old_note, new_note, 1)
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----------------------------------------------------------
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert m.count("?v=60c") == 2, m.count("?v=60c")
m = m.replace("?v=60c", "?v=60d")
json.loads(m)
man.write_text(m, encoding="utf-8")

# ---- README.md --------------------------------------------------------------
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
anchor = "- **v60c (12/24 16:45 당첨 정정)**"
pos = r.find(anchor)
assert pos >= 0
v60d_note = (
    "- **v60d (12/25 20:05 신규 당첨 2건 · 수령 완료)** — 제이 님이 12/25 20:03 실물 사진으로 확인한 신규 경품 2건을 반영했습니다. "
    "**20번째 당첨** `KBS 대하드라마 「문무」 명대사 이벤트`(`forms.gle/RtkZeZ9YYn7qhBYK7`) — "
    "`옥스포드(OXFORD) × KBS 대하드라마 「문무」 피규어 블록`(8Y+ · MADE IN KOREA · 등기번호 `6155-6050-05422` · "
    "한국방송공사우편취급국 접수 → 2026-12-25 06:55 과천우체국 비대면 배달완료 → 20:03 사용자 실물 사진 확인 · 수령 완료). "
    "**21번째 당첨** `국가유산청 2027 정미년 달력 이벤트`(정확한 응모 회차 미확인) — "
    "`2027 丁未年 벽걸이 달력 「고궁의 사계」`(국가유산청 · 20:03 사용자 실물 사진 확인 · 수령 완료). "
    "둘 다 정가가 미확인(특별 제작 굿즈 · 기관 비매품)이라 기대수익에는 더하지 않았습니다. "
    "`wins` 19→**21** · `resultChecked` 19→**21** · 당첨률 0.39→**0.43%** · `received` 9→**11** · "
    "`expectedValue` **174,000원 유지**. 캐시 토큰 `?v=60d`.\n"
)
r = r[:pos] + v60d_note + r[pos:]
rd.write_text(r, encoding="utf-8")

print(
    "data.json v60d 갱신 완료 — 누적", t["entered"], "· 당첨", t["wins"],
    "· 당첨률", t["winRate"], "% · 기대수익", t["expectedValue"], "· 수령", t["received"],
)
