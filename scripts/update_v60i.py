#!/usr/bin/env python3
"""v60i — 2026-12-30 14:06 SOL ETF 메가MGC커피 수령 완료(28번째) + PAIGE & CO MIZUTANI 2027 탁상달력 배송 대기(29번째) 반영

제이 님 지시("둘다반영해")로 두 건을 오피스 웹앱에 반영한다.

1. 28번째 당첨·수령 완료 — SOL ETF 퀴즈 이벤트 「메가MGC커피 (HOT)아메리카노」
   - 2026-12-30 14:02 010-3711-8587 SK플래닛 비즈콘 모바일 쿠폰 510235043427 · 유효기간 ~2027/01/29
   - 추정 출처: HIEL5ludKJ0 「SOL 마이크론커버드콜채권혼합 ETF(0280G0) 상장 기념 퀴즈」
     (12/25 마감 · 메가커피 500명 추첨 · 12/09 피사원 이관 후 12/25 새벽 기참여 확인분)
     5IJ47nZMnTU는 발표 예정 2027-01-15로 별도
   - 금액: 1,500원 (메가MGC커피 HOT 아메리카노 정가)
2. 29번째 당첨·배송 대기 — PAIGE & CO(@by_paigenco) 「MIZUTANI 2027 탁상달력」 1개
   - 2026-12-30 X @byeco86_jay DM 당첨 통보 · #1808 · 144차 · 2026-12-24 응모분 · 피인턴 @5ho7
   - 주최 (주)로운컴퍼니씨앤씨 (서울 마포구 상암산로 76 YTN 뉴스퀘어 18층 · paigenco.com)
   - 회신 기한 2027-01-06(수) · 12/30 제이 DM 회신 승인 · 피인턴 전달 완료, 발송 대기
   - 금액 미확정 → 0원 합산 제외

- 수치: wins 27→29 · resultChecked 27→29 · received 15→16 · expectedValue 461,150→462,650원
  · winRate 0.55→0.59% (29 / 4,882) · entered 4,882 유지
- 캐시 토큰 ?v=60h → ?v=60i (index.html 7곳 · manifest.json 2곳 · 푸터 v60i)
- seed.js 재생성(data.json과 정확히 일치) · README v60i 기록
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60h", d["version"]

STAMP = "12/30 14:06"
WHEN = "2026-12-30 14:06"
VALUE = 1500
OLD_TOTAL = 461150
NEW_TOTAL = OLD_TOTAL + VALUE
assert NEW_TOTAL == 462650

ITEM28 = "메가MGC커피 (HOT)아메리카노"
ITEM28_FULL = "SOL ETF 퀴즈 이벤트 「메가MGC커피 (HOT)아메리카노」"
SRC28 = (
    "2026-12-30 14:02 010-3711-8587 SK플래닛 비즈콘 모바일 쿠폰 510235043427 · 유효기간 ~2027/01/29 · "
    "추정 출처: SOL 마이크론커버드콜채권혼합 ETF(0280G0) 상장 기념 퀴즈 네이버폼 HIEL5ludKJ0"
    "(12/25 마감 · 메가커피 500명 추첨 · 12/09 피사원 이관 후 12/25 새벽 기참여 확인분 · "
    "5IJ47nZMnTU는 발표 예정 2027-01-15로 별도) · 금액 1,500원(메가MGC커피 HOT 아메리카노 정가)"
)
ITEM29 = "MIZUTANI 2027 탁상달력"
ITEM29_FULL = "PAIGE & CO(@by_paigenco) 「MIZUTANI 2027 탁상달력」 1개"
SRC29 = (
    "2026-12-30 X @byeco86_jay DM 당첨 통보 · #1808 · 144차 · 2026-12-24 응모분 · 피인턴 @5ho7 · "
    "주최 (주)로운컴퍼니씨앤씨(서울 마포구 상암산로 76 YTN 뉴스퀘어 18층 · paigenco.com) · "
    "회신 기한 2027-01-06(수) · 12/30 제이 DM 회신 승인 · 피인턴 전달 완료, 발송 대기 · "
    "가격 미확정으로 기대수익 합산 제외"
)

d["version"] = "v60i"
d["updatedAt"] = WHEN

t = d["stats"]["tracking"]
a = d["stats"]["awards"]

# ---- tracking.note -----------------------------------------------------------
tn = t["note"]
assert tn.startswith("12/30 12:00 v60h — "), tn[:80]

old_recv = (
    "실제 수령은 13건(12/30 v60g에서 아누아 수령 반영으로 14건, "
    "12/30 v60h에서 가히 샤쉐 수령 반영으로 15건)이고"
)
new_recv = (
    "실제 수령은 13건(12/30 v60g에서 아누아 수령 반영으로 14건, "
    "12/30 v60h에서 가히 샤쉐 수령 반영으로 15건, "
    "12/30 v60i에서 SOL ETF 메가MGC커피 수령 반영으로 16건)이고"
)
assert tn.count(old_recv) == 1
tn = tn.replace(old_recv, new_recv, 1)

old_pending = "꽃차 키트는 배송 대기, 중구청 네이버페이는 쿠폰 등록 대기이며"
new_pending = (
    "꽃차 키트는 배송 대기, PAIGE & CO 2027 탁상달력(29번째)은 DM 회신 승인 후 배송 대기, "
    "중구청 네이버페이는 쿠폰 등록 대기이며"
)
assert tn.count(old_pending) == 1
tn = tn.replace(old_pending, new_pending, 1)

v60i_head = (
    "12/30 14:06 v60i — 제이 지시('둘다반영해')로 28번째·29번째 당첨 반영: "
    "28번째 당첨·수령 건 " + ITEM28_FULL + " 수령 완료 반영(" + SRC28 + ") · "
    "29번째 당첨·배송 대기 건 " + ITEM29_FULL + " 추가(" + SRC29 + "). "
    "품목별 추정가 합계 461,150 → 462,650원 · 수령 15→16건 · wins 27→29 · resultChecked 27→29 · "
    "당첨률 0.55→0.59% · entered 4,882 유지. "
)
t["note"] = v60i_head + tn

# ---- 수치 -------------------------------------------------------------------
t["expectedValue"] = NEW_TOTAL     # 462,650
t["received"] = 16                 # 15 → 16 (SOL ETF 메가커피 수령)
t["wins"] = 29
t["resultChecked"] = 29
t["entered"] = 4882
t["winRate"] = round(t["wins"] / t["entered"] * 100, 2)  # 29 / 4,882 = 0.59

assert t["expectedValue"] == 462650 and t["received"] == 16
assert t["wins"] == 29 and t["resultChecked"] == 29 and t["winRate"] == 0.59
assert t["entered"] == 4882
assert t["note"].startswith("12/30 14:06 v60i — 제이 지시('둘다반영해')")
assert "461,150 → 462,650원" in t["note"] and "수령 15→16건" in t["note"]
assert "wins 27→29" in t["note"] and "resultChecked 27→29" in t["note"]
assert "당첨률 0.55→0.59%" in t["note"]
assert "12/30 v60i에서 SOL ETF 메가MGC커피 수령 반영으로 16건" in t["note"]
assert "가격 미확정으로 기대수익 합산 제외" in t["note"]
assert "510235043427" in t["note"] and "~2027/01/29" in t["note"]
assert "HIEL5ludKJ0" in t["note"] and "5IJ47nZMnTU" in t["note"] and "2027-01-15" in t["note"]
assert "1,500원" in t["note"] and "메가MGC커피 HOT 아메리카노 정가" in t["note"]
assert "by_paigenco" in t["note"] and "#1808" in t["note"] and "144차" in t["note"]
assert "로운컴퍼니씨앤씨" in t["note"] and "paigenco.com" in t["note"] and "2027-01-06(수)" in t["note"]

# ---- awards.note ------------------------------------------------------------
an = a["note"]
old_end = "누적 당첨 27건 · 수령 15건 · 기대수익 461,150원."
assert an.endswith(old_end), an[-80:]
an = an[: -len(old_end)] + "누적 당첨 29건 · 수령 16건 · 기대수익 462,650원."

v60i_awards = (
    "12/30 14:06 v60i 제이 지시('둘다반영해') — 28번째 당첨·수령 건 " + ITEM28_FULL + " 수령 완료 반영(" + SRC28 + ") · "
    "29번째 당첨·배송 대기 건 " + ITEM29_FULL + " 추가(" + SRC29 + "). "
    "품목별 추정가 합계 461,150 → 462,650원 · 수령 15→16건 · 누적 당첨 29건 · 수령 16건 · 기대수익 462,650원. "
)
a["note"] = v60i_awards + an

assert a["note"].startswith("12/30 14:06 v60i 제이 지시('둘다반영해')")
assert a["note"].endswith("누적 당첨 29건 · 수령 16건 · 기대수익 462,650원.")
assert "510235043427" in a["note"] and "by_paigenco" in a["note"]
assert "가격 미확정으로 기대수익 합산 제외" in a["note"]
assert a["today"] == 5

# ---- 5F 피비서 상태 줄 -------------------------------------------------------
f5 = next(f for f in d["floors"] if f["id"] == "5")
old_line = (
    "피비서 · [12/30 12:00] v60h 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 27건 · 수령 15건 · 기대수익 461,150원"
)
assert f5["line"] == old_line, f5["line"]
f5["line"] = (
    "피비서 · [12/30 14:06] v60i 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 29건 · 수령 16건 · 기대수익 462,650원"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html -------------------------------------------------------------
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
assert s.count("?v=60h") == 7, s.count("?v=60h")
s = s.replace("?v=60h", "?v=60i")
assert "바이코 AI 오피스 v60h" in s
s = s.replace("바이코 AI 오피스 v60h", "바이코 AI 오피스 v60i")

old_note = "가히 캐비아 앰플 샤쉐 포함) · 수령 15건."
new_note = (
    "가히 캐비아 앰플 샤쉐 · 메가MGC커피 HOT 아메리카노 · "
    "PAIGE & CO MIZUTANI 2027 탁상달력 포함) · 수령 16건."
)
assert old_note in s
s = s.replace(old_note, new_note, 1)
assert s.count("당첨 27건(") == 1
s = s.replace("당첨 27건(", "당첨 29건(", 1)
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----------------------------------------------------------
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert m.count("?v=60h") == 2, m.count("?v=60h")
m = m.replace("?v=60h", "?v=60i")
json.loads(m)
man.write_text(m, encoding="utf-8")

# ---- README.md --------------------------------------------------------------
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
anchor = "- **v60h (12/30 12:00 가히 캐비아 피디알엔 이지에프 앰플 샤쉐 수령 완료 · 당첨 26→27건 · 수령 14→15건 · 기대수익 448,700→461,150원)**"
pos = r.find(anchor)
assert pos >= 0
v60i_note = (
    "- **v60i (12/30 14:06 SOL ETF 메가MGC커피 수령 완료 + PAIGE & CO MIZUTANI 2027 탁상달력 배송 대기 · 당첨 27→29건 · 수령 15→16건 · 기대수익 461,150→462,650원)** — "
    "제이 님 지시(\"둘다반영해\")로 두 건을 반영했습니다. "
    "**28번째 당첨·수령 완료** `" + ITEM28_FULL + "` — `2026-12-30 14:02` `010-3711-8587` SK플래닛 비즈콘 모바일 쿠폰 `510235043427` · 유효기간 `~2027/01/29` · "
    "추정 출처는 SOL 마이크론커버드콜채권혼합 ETF(0280G0) 상장 기념 퀴즈 네이버폼 `HIEL5ludKJ0`(12/25 마감 · 메가커피 500명 추첨 · 12/09 피사원 이관 후 12/25 새벽 기참여 확인분, `5IJ47nZMnTU`는 발표 예정 `2027-01-15`로 별도) · "
    "금액 **1,500원**(메가MGC커피 HOT 아메리카노 정가). "
    "**29번째 당첨·배송 대기** `PAIGE & CO(@by_paigenco)` 「MIZUTANI 2027 탁상달력」 1개 — `2026-12-30` X `@byeco86_jay` DM 당첨 통보(`#1808` · `144차` · `2026-12-24` 응모분 · 피인턴 `@5ho7`) · "
    "주최 `(주)로운컴퍼니씨앤씨`(서울 마포구 상암산로 76 YTN 뉴스퀘어 18층 · `paigenco.com`) · 회신 기한 `2027-01-06(수)` · 12/30 제이 님 DM 회신 승인·피인턴 전달 완료, 발송 대기 · "
    "**가격 미확정으로 기대수익 합산 제외**(0원). "
    "품목별 추정가 합계 461,150 → **462,650원** · `wins` 27→**29** · `resultChecked` 27→**29** · `received` 15→**16** · "
    "당첨률 0.55→**0.59%**(29 / 4,882) · `entered` 4,882 유지. 캐시 토큰 `?v=60i`.\n"
)
r = r[:pos] + v60i_note + r[pos:]
rd.write_text(r, encoding="utf-8")

print(
    "data.json v60i 갱신 완료 — 기대수익", t["expectedValue"],
    "· 당첨", t["wins"], "· 당첨률", t["winRate"], "% · 수령", t["received"],
    "· 합계 검산", NEW_TOTAL,
)
