#!/usr/bin/env python3
"""v60h — 2026-12-30 12:00 가히 캐비아 피디알엔 이지에프 앰플 샤쉐 수령 완료 반영

제이 님 지시("응 모두반영해")로 27번째 당첨/전원증정 수령 건
「가히 캐비아 피디알엔 이지에프 앰플 샤쉐 (2ml×4ea, 8ml)」의 수령 확인(2026-12-30)을 반영한다.

- 수령 확인: 2026-12-30 롯데택배 2617-3135-4791 · 발송처 [주]코리아테크
- 응모 출처: 2F 피사원(테블릿, @jei848) — 2026-12-20 18:00 회차,
  순풍선우용여 X 가히(YouTube jM_3BA4HUbE) 「5성급 호텔 조식… 선우용여가 반해버린 화제템」
  (참여자 전원 증정 체험 샘플 · 좋아요+댓글+캡처 · 구글폼 forms.gle/pBNrSBcSYohroaAp9 제출)
- 반영 금액: 12,450원 (2026-12-30 에누리 20ml 최저가 31,130원 × 8/20 실판매 최저가 환산 보수 기준)
  · 메모: "정가 환산 58,000원(20ml 정가 145,000원 기준), 무료배송 최저가 환산 약 13,430원, 전원 증정 체험 샘플"
- 상태: 수령 완료 (received 14 → 15건, wins 26 → 27건, resultChecked 26 → 27건)
- 기대수익: 448,700원 + 12,450원 = 461,150원
- 당첨률: 27 / 4,882 = 0.55%
- 아누아 글로우밤 스페셜키트: v60g의 132,000원 유지
- 캐시 토큰 ?v=60g → ?v=60h (index.html 7곳 · manifest.json 2곳 · 푸터 v60h)
- seed.js 재생성(data.json과 정확히 일치) · README v60h 기록
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60g", d["version"]

STAMP = "12/30 12:00"
WHEN = "2026-12-30 12:00"
ITEM = "가히 캐비아 피디알엔 이지에프 앰플 샤쉐"
ITEM_FULL = "가히 캐비아 피디알엔 이지에프 앰플 샤쉐(2ml×4ea · 8ml)"
VALUE = 12450
OLD_TOTAL = 448700
NEW_TOTAL = OLD_TOTAL + VALUE
assert NEW_TOTAL == 461150
MEMO = "정가 환산 58,000원(20ml 정가 145,000원 기준), 무료배송 최저가 환산 약 13,430원, 전원 증정 체험 샘플"

SRC = (
    "2F 피사원(테블릿 · @jei848) 2026-12-20 18:00 회차 · "
    "순풍선우용여 X 가히(YouTube jM_3BA4HUbE) 「5성급 호텔 조식… 선우용여가 반해버린 화제템」 · "
    "참여자 전원 증정 체험 샘플(좋아요+댓글+캡처 · 구글폼 forms.gle/pBNrSBcSYohroaAp9 제출)"
)
SHIP = "2026-12-30 롯데택배 2617-3135-4791 수령 확인 · 발송처 [주]코리아테크"
PRICE = (
    "반영 12,450원(2026-12-30 에누리 20ml 최저가 31,130원 × 8/20 실판매 최저가 환산 보수 기준 · "
    + MEMO + ")"
)

d["version"] = "v60h"
d["updatedAt"] = WHEN

t = d["stats"]["tracking"]
a = d["stats"]["awards"]

# ---- tracking.note -----------------------------------------------------------
tn = t["note"]
assert tn.startswith("12/30 11:52 v60g — "), tn[:80]

old_recv = "실제 수령은 13건(12/30 v60g에서 아누아 수령 반영으로 14건)이고"
new_recv = (
    "실제 수령은 13건(12/30 v60g에서 아누아 수령 반영으로 14건, "
    "12/30 v60h에서 가히 샤쉐 수령 반영으로 15건)이고"
)
assert tn.count(old_recv) == 1
tn = tn.replace(old_recv, new_recv, 1)

old_tail = (
    "→ 수령 13→14건 · 기대수익 338,700→448,700원 · 당첨 26건 유지."
)
assert tn.endswith(old_tail), tn[-120:]
tn = tn + (
    " 12/30 12:00 v60h — 27번째 당첨·전원증정 수령 건 " + ITEM_FULL + " 수령 완료 반영"
    "(" + SHIP + " · " + SRC + " · " + PRICE + ") → "
    "수령 14→15건 · 기대수익 448,700→461,150원 · 당첨 26→27건 · 당첨률 0.53→0.55%."
)

v60h_head = (
    "12/30 12:00 v60h — 제이 지시('응 모두반영해')로 27번째 당첨·전원증정 수령 건 "
    + ITEM_FULL + " 수령 완료 반영"
    "(" + SHIP + " · " + SRC + " · " + PRICE + "). "
    "품목별 추정가 합계 448,700 → 461,150원 · 수령 14→15건 · wins 26→27 · resultChecked 26→27 · "
    "당첨률 0.53→0.55% · entered 4,882 유지. "
)
t["note"] = v60h_head + tn

# ---- 수치 -------------------------------------------------------------------
t["expectedValue"] = NEW_TOTAL     # 461,150
t["received"] = 15                 # 14 → 15 (가히 샤쉐 수령)
t["wins"] = 27
t["resultChecked"] = 27
t["winRate"] = round(t["wins"] / t["entered"] * 100, 2)  # 27 / 4,882 = 0.55
t["entered"] = 4882

assert t["expectedValue"] == 461150 and t["received"] == 15
assert t["wins"] == 27 and t["resultChecked"] == 27 and t["winRate"] == 0.55
assert t["entered"] == 4882
assert t["note"].startswith("12/30 12:00 v60h — ")
assert "448,700 → 461,150원" in t["note"] and "수령 14→15건" in t["note"]
assert "wins 26→27" in t["note"] and "resultChecked 26→27" in t["note"]
assert "당첨률 0.53→0.55%" in t["note"]
assert "12/30 v60h에서 가히 샤쉐 수령 반영으로 15건" in t["note"]
assert MEMO in t["note"] and "2617-3135-4791" in t["note"]
assert "jM_3BA4HUbE" in t["note"] and "forms.gle/pBNrSBcSYohroaAp9" in t["note"]

# ---- awards.note ------------------------------------------------------------
an = a["note"]
old_end = "누적 당첨 26건 · 수령 14건 · 기대수익 448,700원."
assert an.endswith(old_end), an[-80:]
an = an[: -len(old_end)] + "누적 당첨 27건 · 수령 15건 · 기대수익 461,150원."

v60h_awards = (
    "12/30 12:00 v60h 제이 지시('응 모두반영해') — 27번째 당첨·전원증정 수령 건 "
    + ITEM_FULL + " 수령 완료 반영"
    "(" + SHIP + " · " + SRC + " · " + PRICE + "). "
    "품목별 추정가 합계 448,700 → 461,150원 · 수령 14→15건 · 누적 당첨 27건 · 수령 15건 · 기대수익 461,150원. "
)
a["note"] = v60h_awards + an

assert a["note"].startswith("12/30 12:00 v60h 제이 지시")
assert a["note"].endswith("누적 당첨 27건 · 수령 15건 · 기대수익 461,150원.")
assert MEMO in a["note"] and "2617-3135-4791" in a["note"]
assert a["today"] == 5

# ---- 5F 피비서 상태 줄 -------------------------------------------------------
f5 = next(f for f in d["floors"] if f["id"] == "5")
old_line = (
    "피비서 · [12/30 11:52] v60g 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 26건 · 수령 14건 · 기대수익 448,700원"
)
assert f5["line"] == old_line, f5["line"]
f5["line"] = (
    "피비서 · [12/30 12:00] v60h 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 27건 · 수령 15건 · 기대수익 461,150원"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html -------------------------------------------------------------
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
assert s.count("?v=60g") == 7, s.count("?v=60g")
s = s.replace("?v=60g", "?v=60h")
assert "바이코 AI 오피스 v60g" in s
s = s.replace("바이코 AI 오피스 v60g", "바이코 AI 오피스 v60h")

old_note = "아누아 글로우밤 스페셜키트 포함) · 수령 14건."
new_note = "아누아 글로우밤 스페셜키트 · 가히 캐비아 앰플 샤쉐 포함) · 수령 15건."
assert old_note in s
s = s.replace(old_note, new_note, 1)
assert s.count("당첨 26건(") == 1
s = s.replace("당첨 26건(", "당첨 27건(", 1)
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----------------------------------------------------------
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert m.count("?v=60g") == 2, m.count("?v=60g")
m = m.replace("?v=60g", "?v=60h")
json.loads(m)
man.write_text(m, encoding="utf-8")

# ---- README.md --------------------------------------------------------------
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
anchor = "- **v60g (12/30 11:52 아누아 글로우밤 스페셜키트 수령 완료 · 기대수익 338,700→448,700원 · 수령 13→14건)**"
pos = r.find(anchor)
assert pos >= 0
v60h_note = (
    "- **v60h (12/30 12:00 가히 캐비아 피디알엔 이지에프 앰플 샤쉐 수령 완료 · 당첨 26→27건 · 수령 14→15건 · 기대수익 448,700→461,150원)** — "
    "제이 님 지시(\"응 모두반영해\")로 **27번째 당첨·전원증정 수령 건** `" + ITEM_FULL + "`의 "
    "**수령 완료**(2026-12-30 롯데택배 `2617-3135-4791` · 발송처 `[주]코리아테크` · 수령일 2026-12-30)를 반영했습니다. "
    "응모 출처는 **2F 피사원(테블릿 · `@jei848`)** — `2026-12-20 18:00` 회차 · 순풍선우용여 X 가히(YouTube `jM_3BA4HUbE`) "
    "「5성급 호텔 조식… 선우용여가 반해버린 화제템」 참여자 전원 증정 체험 샘플(좋아요+댓글+캡처 · 구글폼 `forms.gle/pBNrSBcSYohroaAp9` 제출). "
    "반영 금액은 **12,450원**(2026-12-30 에누리 20ml 최저가 31,130원 × 8/20 실판매 최저가 환산 보수 기준 · "
    + MEMO + "). "
    "품목별 추정가 합계 448,700 → **461,150원** · `wins` 26→**27** · `resultChecked` 26→**27** · `received` 14→**15** · "
    "당첨률 0.53→**0.55%** · `entered` 4,882 유지. 아누아 글로우밤 스페셜키트는 v60g의 **132,000원 유지**(왼쪽 아래 흰색 원통형은 본품 립밤이 아니라 리본 세안/헤어밴드로 보여 변동 없음 · `Hidden Gift` 미개봉). "
    "캐시 토큰 `?v=60h`.\n"
)
r = r[:pos] + v60h_note + r[pos:]
rd.write_text(r, encoding="utf-8")

print(
    "data.json v60h 갱신 완료 — 기대수익", t["expectedValue"],
    "· 당첨", t["wins"], "· 당첨률", t["winRate"], "% · 수령", t["received"],
    "· 합계 검산", NEW_TOTAL,
)
