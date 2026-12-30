#!/usr/bin/env python3
"""v60g — 2026-12-30 11:52 아누아 글로우밤 스페셜키트 수령 완료 반영

제이 님 지시("저 사진으로 유추해서 오피스에 반영해")로 17번째 당첨
X @anua_kr 「아누아 글로우밤 스페셜키트」의 수령 완료(2026-12-30 제이 실물 사진 확인)를
반영한다.

- 단가 근거: 올리브영 2026-12-30 기준 아누아 글로우밤 8종 정가 22,000원/개(행사가 15,900원)
- 반영 금액: 132,000원 (사진에서 뽁뽁이 밖으로 확인되는 본품 6개 × 22,000원,
  전면 Hidden Gift 상자 및 키링·리본 굿즈 미포함 보수 기준)
  · 메모: "사진 기준 본품 6개×22,000원=132,000원 추정(행사가 95,400원, Hidden Gift 포함 8종 시 176,000원)"
- 기존 아누아 항목은 v60f에서 단품 정가 22,000원으로 합산되어 있었으므로 차액 +110,000원만 반영
  → expectedValue 338,700 → 448,700원
- 수령 상태: 수령 완료 · received 13 → 14 (수령일 2026-12-30)
- wins 26 · resultChecked 26 · winRate 0.53% · entered 4,882 유지
- 캐시 토큰 ?v=60f → ?v=60g (index.html 7곳 · manifest.json 2곳 · 푸터 v60g)
- seed.js 재생성(data.json과 정확히 일치) · README v60g 기록
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60f", d["version"]

# v60f 품목별 추정가 목록에서 아누아 항목만 교체 (단품 정가 22,000 → 본품 6개 추정 132,000)
ITEMS_V60F = [
    ("식세기캡슐세제", 15000),
    ("맥날치킨세트", 8500),
    ("패딩목도리 ×2", 20000),
    ("이디야", 3500),
    ("BHC 뿌링클 + 콜라 1.25L", 25000),
    ("투썸 생블루베리 요거트 생크림(조각 기준)", 6500),
    ("커피권(약 3,000원) ×6", 18000),
    ("무양서원 꽃차 키트 '무진의 별'", 15000),
    ("네이버페이 2만 원권(서울 중구청)", 20000),
    ("전국 편의점 금액권 1만 원권(컬쳐랜드)", 10000),
    ("씨네큐브 배리어프리 상영회 초대권 1인", 10000),
    ("꿈돌이 인형 20cm(대전TV)", 15000),
    ("아누아 글로우밤 스페셜키트(단품 정가)", 22000),
    ("「한글로 5개국어 물려준 엄마이야기」 도서(정가)", 14000),
    ("톤28 해남 404 펩타시카 새벽크림(정가)", 42000),
    ("옥스포드 × KBS 「문무」 피규어 블록", 15000),
    ("파리바게뜨 파란라벨 멀티그레인 호밀빵(정가)", 6200),
    ("국가유산청 2027 달력 「고궁의 사계」(제이 지정)", 10000),
    ("유니티 심포니 오케스트라 청중단 '유니즌'(제이 지정)", 60000),
    ("포토카드 1개(제이 지정)", 3000),
    ("문구전 2026 겨울 입장권 패스", 0),
    ("유백 OnceHuman 9위 미츠코/낙진네 패스", 0),
]
assert sum(v for _, v in ITEMS_V60F) == 338700

ITEMS_V60G = [
    (name, 132000 if name.startswith("아누아 ") else value)
    for name, value in ITEMS_V60F
]
TOTAL = sum(v for _, v in ITEMS_V60G)
assert TOTAL == 448700, TOTAL
assert TOTAL - 338700 == 110000

ANUA_MEMO = (
    "사진 기준 본품 6개×22,000원=132,000원 추정"
    "(행사가 95,400원, Hidden Gift 포함 8종 시 176,000원)"
)

d["version"] = "v60g"
d["updatedAt"] = "2026-12-30 11:52"

t = d["stats"]["tracking"]
a = d["stats"]["awards"]

# ---- tracking.note -----------------------------------------------------------
tn = t["note"]
assert tn.startswith("12/26 21:30 v60f — "), tn[:80]

# 기존 문장 중 현재 상태를 말하는 부분을 정정
old_recv = "실제 수령은 13건이고"
new_recv = "실제 수령은 13건(12/30 v60g에서 아누아 수령 반영으로 14건)이고"
assert tn.count(old_recv) == 1
tn = tn.replace(old_recv, new_recv, 1)

old_anua = (
    "아누아 키트는 정가가 확정되지 않아 기대수익에 더하지 않았고, "
    "12/24 09:57 @anua_kr 회신('배송지 취합 후 차주 내 발송' · 캡처 미리보기 '정보 전달해 주셔서 감사합니다! 💌 금주 ...' — 차주/금주 표현 차이 있음)으로 "
    "발송 대기 중이라 수령은 그대로입니다."
)
new_anua = (
    "아누아 키트는 v60e까지 정가가 확정되지 않아 기대수익에 더하지 않았고, "
    "12/24 09:57 @anua_kr 회신('배송지 취합 후 차주 내 발송' · 캡처 미리보기 '정보 전달해 주셔서 감사합니다! 💌 금주 ...' — 차주/금주 표현 차이 있음)으로 "
    "발송 대기 중이었으나, 12/30 v60g에서 2026-12-30 제이 실물 사진으로 수령 완료를 확인해 "
    "본품 6개×22,000원=132,000원 추정으로 기대수익에 반영하고 수령에 포함했습니다."
)
assert tn.count(old_anua) == 1
tn = tn.replace(old_anua, new_anua, 1)

old_tail = (
    "유백 OnceHuman 9위 미츠코/낙진네 패스 0원 = 합계 338,700원(투썸이 홀케이크면 +2~3만 원 별도)."
)
assert tn.endswith(old_tail), tn[-120:]
tn = tn + (
    " 12/30 11:52 v60g — 17번째 당첨 X @anua_kr 「아누아 글로우밤 스페셜키트」 수령 완료"
    "(2026-12-30 제이 실물 사진 확인 · " + ANUA_MEMO + " · 기존 단품 정가 22,000원 → 132,000원 · +110,000원) → "
    "수령 13→14건 · 기대수익 338,700→448,700원 · 당첨 26건 유지."
)

v60g_head = (
    "12/30 11:52 v60g — 제이 직접 지시('저 사진으로 유추해서 오피스에 반영해')로 "
    "17번째 당첨 X @anua_kr 「아누아 글로우밤 스페셜키트」 수령 완료 반영"
    "(2026-12-30 제이 실물 사진 확인 · " + ANUA_MEMO + " · 기존 단품 정가 22,000원 → 132,000원 · +110,000원). "
    "품목별 추정가 합계 338,700 → 448,700원 · 수령 13→14건 · wins 26 · resultChecked 26 · "
    "당첨률 0.53% · entered 4,882 유지. "
)
t["note"] = v60g_head + tn

# ---- 수치 -------------------------------------------------------------------
t["expectedValue"] = TOTAL          # 448,700
t["received"] = 14                  # 13 → 14 (아누아 수령)
t["wins"] = 26
t["resultChecked"] = 26
t["winRate"] = round(t["wins"] / t["entered"] * 100, 2)  # 26 / 4,882 = 0.53
t["entered"] = 4882

assert t["expectedValue"] == 448700 and t["received"] == 14
assert t["wins"] == 26 and t["resultChecked"] == 26 and t["winRate"] == 0.53
assert t["entered"] == 4882
assert t["note"].startswith("12/30 11:52 v60g — ")
assert "합계 338,700 → 448,700원" in t["note"]
assert "수령 13→14건" in t["note"] and "수령 13→14건" in t["note"][:600]
assert ANUA_MEMO in t["note"]

# ---- awards.note ------------------------------------------------------------
an = a["note"]
assert an.endswith("누적 당첨 26건 · 수령 13건 · 기대수익 338,700원."), an[-80:]
an = an[: -len("누적 당첨 26건 · 수령 13건 · 기대수익 338,700원.")] + (
    "누적 당첨 26건 · 수령 14건 · 기대수익 448,700원."
)

v60g_awards = (
    "12/30 11:52 v60g 제이 직접 지시('저 사진으로 유추해서 오피스에 반영해') — "
    "17번째 당첨 X @anua_kr 「아누아 글로우밤 스페셜키트」 수령 완료 반영"
    "(2026-12-30 제이 실물 사진 확인 · " + ANUA_MEMO + " · 기존 단품 정가 22,000원 → 132,000원 · +110,000원). "
    "품목별 추정가 합계 338,700 → 448,700원 · 수령 13→14건 · 누적 당첨 26건 · 수령 14건 · 기대수익 448,700원. "
)
a["note"] = v60g_awards + an

assert a["note"].startswith("12/30 11:52 v60g 제이 직접 지시")
assert a["note"].endswith("누적 당첨 26건 · 수령 14건 · 기대수익 448,700원.")
assert ANUA_MEMO in a["note"]
assert a["today"] == 5

# ---- 5F 피비서 상태 줄 -------------------------------------------------------
f5 = next(f for f in d["floors"] if f["id"] == "5")
old_line = (
    "피비서 · [12/26 21:30] v60f 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 26건 · 수령 13건 · 기대수익 338,700원"
)
assert f5["line"] == old_line, f5["line"]
f5["line"] = (
    "피비서 · [12/30 11:52] v60g 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 26건 · 수령 14건 · 기대수익 448,700원"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html -------------------------------------------------------------
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
assert s.count("?v=60f") == 7, s.count("?v=60f")
s = s.replace("?v=60f", "?v=60g")
assert "바이코 AI 오피스 v60f" in s
s = s.replace("바이코 AI 오피스 v60f", "바이코 AI 오피스 v60g")

old_note = "파리바게뜨 호밀빵 포함) · 수령 13건."
new_note = "파리바게뜨 호밀빵 · 아누아 글로우밤 스페셜키트 포함) · 수령 14건."
assert old_note in s
s = s.replace(old_note, new_note, 1)
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----------------------------------------------------------
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert m.count("?v=60f") == 2, m.count("?v=60f")
m = m.replace("?v=60f", "?v=60g")
json.loads(m)
man.write_text(m, encoding="utf-8")

# ---- README.md --------------------------------------------------------------
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
anchor = "- **v60f (12/26 21:30 기대수익 180,000→338,700원 · 품목별 추정가 기준 교체)**"
pos = r.find(anchor)
assert pos >= 0
v60g_note = (
    "- **v60g (12/30 11:52 아누아 글로우밤 스페셜키트 수령 완료 · 기대수익 338,700→448,700원 · 수령 13→14건)** — "
    "제이 님 지시(\"저 사진으로 유추해서 오피스에 반영해\")로 17번째 당첨 X `@anua_kr` 「아누아 글로우밤 스페셜키트」의 "
    "**수령 완료**(2026-12-30 제이 실물 사진 확인 · 수령일 2026-12-30)를 반영했습니다. "
    "사진에서 뽁뽁이 밖으로 확인되는 본품 **6개 × 22,000원**(올리브영 정가 기준 · 8종 행사가 15,900원) = "
    "**132,000원 추정**(행사가 기준 95,400원, 전면 `Hidden Gift` 상자·키링·리본 굿즈 미포함 보수 기준, Hidden Gift 포함 8종 시 176,000원). "
    "기존 v60f 아누아 단품 정가 22,000원에서 **+110,000원** → `expectedValue` 338,700→**448,700원** · "
    "`received` 13→**14** · `wins` 26 · `resultChecked` 26 · 당첨률 0.53% · `entered` 4,882 유지. 캐시 토큰 `?v=60g`.\n"
)
r = r[:pos] + v60g_note + r[pos:]
rd.write_text(r, encoding="utf-8")

print(
    "data.json v60g 갱신 완료 — 기대수익", t["expectedValue"],
    "· 당첨", t["wins"], "· 당첨률", t["winRate"], "% · 수령", t["received"],
    "· 합계 검산", TOTAL,
)
