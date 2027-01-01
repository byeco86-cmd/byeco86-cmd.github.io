#!/usr/bin/env python3
"""v60j — 2027-01-01 12:30 30번째 당첨: 조랭이떡 아케이드(joraeng_arcade) 「스완 송 스팀 키 나눔 이벤트」 반영

제이 님 지시("당첨 반영해")로 30번째 확정 당첨을 오피스 웹앱에 반영한다.

- 30번째 당첨·수령 건 — 조랭이떡 아케이드(joraeng_arcade · 조랭이떡의 쫀득한 게임리뷰 · 팔로워 37명)
  「스완 송 스팀 키 나눔 이벤트」 · 스완 송(Swan Song) 스팀 게임 키 1매
  - 2026-12-31 21:55 Threads DM 수신 · 제이 Threads 직접 DM 수신 · 2027-01-01 12:25 제이 캡처 전달
  - 스팀 키 DM 수령(비공개) · 스팀 등록 대기 → 쿠폰·키 등록 대기 건은 수령 집계 보류(중구청 네이버페이와 같은 기준) · 수령 16건 유지
  - 정확한 게임 타이틀 미확정(오르골 퍼즐 Swan Song vs Vampire: The Masquerade – Swansong) → 가격 미확정으로 기대수익 합산 제외(0원)

  ⚠️ 스팀 키 문자열 원본은 이 스크립트·data.json·seed.js·README·커밋 어디에도 기록하지 않는다(비공개 표기만).

- 수치: wins 29→30 · resultChecked 29→30 · winRate 0.59→0.61% (30 / 4,882)
  · expectedValue 462,650원 유지 · received 16건 유지 · entered 4,882 유지
- 캐시 토큰 ?v=60i → ?v=60j (index.html 7곳 · manifest.json 2곳 · 푸터 v60j)
- seed.js 재생성(data.json과 정확히 일치) · README v60j 기록
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60i", d["version"]

STAMP = "01/01 12:30"
WHEN = "2027-01-01 12:30"

ITEM30 = "스완 송(Swan Song) 스팀 게임 키 1매"
ITEM30_FULL = "조랭이떡 아케이드(joraeng_arcade) 「스완 송 스팀 키 나눔 이벤트」 " + ITEM30
SRC30 = (
    "2026-12-31 21:55 Threads DM 수신 · @joraeng_arcade(조랭이떡의 쫀득한 게임리뷰 · 팔로워 37명) · "
    "제이 Threads 직접 DM 수신 · 2027-01-01 12:25 제이 캡처 전달 · 스팀 키 DM 수령(비공개) · 스팀 등록 대기 · "
    "정확한 게임 타이틀 미확정(오르골 퍼즐 Swan Song vs Vampire: The Masquerade – Swansong) · "
    "가격 미확정으로 기대수익 합산 제외"
)

d["version"] = "v60j"
d["updatedAt"] = WHEN

t = d["stats"]["tracking"]
a = d["stats"]["awards"]

# ---- tracking.note -----------------------------------------------------------
tn = t["note"]
assert tn.startswith("12/30 14:06 v60i — "), tn[:80]

old_pending = "PAIGE & CO 2027 탁상달력(29번째)은 DM 회신 승인 후 배송 대기, 중구청 네이버페이는 쿠폰 등록 대기이며"
new_pending = (
    "PAIGE & CO 2027 탁상달력(29번째)은 DM 회신 승인 후 배송 대기, "
    "조랭이떡 아케이드 스완 송 스팀 키(30번째)는 DM 수령 후 스팀 등록 대기(키 문자열 비공개), "
    "중구청 네이버페이는 쿠폰 등록 대기이며"
)
assert tn.count(old_pending) == 1
tn = tn.replace(old_pending, new_pending, 1)

v60j_head = (
    "01/01 12:30 v60j — 제이 지시('당첨 반영해')로 30번째 당첨 반영: "
    "30번째 당첨·수령 건 " + ITEM30_FULL + " 수령 완료 반영(" + SRC30 + "). "
    "품목별 추정가 합계 462,650원 유지 · 수령 16건 유지(등록 대기 기준) · wins 29→30 · resultChecked 29→30 · "
    "당첨률 0.59→0.61% · entered 4,882 유지. "
)
t["note"] = v60j_head + tn

# ---- 수치 -------------------------------------------------------------------
t["expectedValue"] = 462650     # 유지(가격 미확정 0원 합산 제외)
t["received"] = 16              # 유지(스팀 키 DM 수령 · 스팀 등록 대기)
t["wins"] = 30
t["resultChecked"] = 30
t["entered"] = 4882
t["winRate"] = round(t["wins"] / t["entered"] * 100, 2)  # 30 / 4,882 = 0.61

assert t["expectedValue"] == 462650 and t["received"] == 16
assert t["wins"] == 30 and t["resultChecked"] == 30 and t["winRate"] == 0.61
assert t["entered"] == 4882
assert t["note"].startswith("01/01 12:30 v60j — 제이 지시('당첨 반영해')")
assert "wins 29→30" in t["note"] and "resultChecked 29→30" in t["note"]
assert "당첨률 0.59→0.61%" in t["note"]
assert "품목별 추정가 합계 462,650원 유지" in t["note"] and "수령 16건 유지" in t["note"]
assert "조랭이떡 아케이드(joraeng_arcade) 「스완 송 스팀 키 나눔 이벤트」" in t["note"]
assert "2026-12-31 21:55 Threads DM 수신" in t["note"] and "@joraeng_arcade" in t["note"]
assert "스팀 키 DM 수령(비공개)" in t["note"] and "스팀 등록 대기" in t["note"]
assert "가격 미확정으로 기대수익 합산 제외" in t["note"]
assert "조랭이떡 아케이드 스완 송 스팀 키(30번째)는 DM 수령 후 스팀 등록 대기(키 문자열 비공개)" in t["note"]

# ---- awards.note ------------------------------------------------------------
an = a["note"]
old_end = "누적 당첨 29건 · 수령 16건 · 기대수익 462,650원."
assert an.endswith(old_end), an[-80:]
an = an[: -len(old_end)] + "누적 당첨 30건 · 수령 16건 · 기대수익 462,650원."

v60j_awards = (
    "01/01 12:30 v60j 제이 지시('당첨 반영해') — 30번째 당첨·수령 건 " + ITEM30_FULL + " 수령 완료 반영(" + SRC30 + "). "
    "품목별 추정가 합계 462,650원 유지 · 수령 16건 유지 · 누적 당첨 30건 · 수령 16건 · 기대수익 462,650원. "
)
a["note"] = v60j_awards + an

assert a["note"].startswith("01/01 12:30 v60j 제이 지시('당첨 반영해')")
assert a["note"].endswith("누적 당첨 30건 · 수령 16건 · 기대수익 462,650원.")
assert "조랭이떡 아케이드(joraeng_arcade)" in a["note"] and "가격 미확정으로 기대수익 합산 제외" in a["note"]
assert a["today"] == 5

# ---- 5F 피비서 상태 줄 -------------------------------------------------------
f5 = next(f for f in d["floors"] if f["id"] == "5")
old_line = (
    "피비서 · [12/30 14:06] v60i 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 29건 · 수령 16건 · 기대수익 462,650원"
)
assert f5["line"] == old_line, f5["line"]
f5["line"] = (
    "피비서 · [01/01 12:30] v60j 배포 · 7개 층 19명 체제(6F 펜트하우스 ~ B1F 잡일담당) · "
    "누적 4,882건 · 당첨 30건 · 수령 16건 · 기대수익 462,650원"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- index.html -------------------------------------------------------------
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
assert s.count("?v=60i") == 7, s.count("?v=60i")
s = s.replace("?v=60i", "?v=60j")
assert "바이코 AI 오피스 v60i" in s
s = s.replace("바이코 AI 오피스 v60i", "바이코 AI 오피스 v60j")

old_note = "PAIGE & CO MIZUTANI 2027 탁상달력 포함) · 수령 16건."
new_note = "PAIGE & CO MIZUTANI 2027 탁상달력 · 스완 송 스팀 키 포함) · 수령 16건."
assert old_note in s
s = s.replace(old_note, new_note, 1)
assert s.count("당첨 29건(") == 1
s = s.replace("당첨 29건(", "당첨 30건(", 1)
idx.write_text(s, encoding="utf-8")

# ---- manifest.json ----------------------------------------------------------
man = ROOT / "manifest.json"
m = man.read_text(encoding="utf-8")
assert m.count("?v=60i") == 2, m.count("?v=60i")
m = m.replace("?v=60i", "?v=60j")
json.loads(m)
man.write_text(m, encoding="utf-8")

# ---- README.md --------------------------------------------------------------
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
anchor = "- **v60i (12/30 14:06 SOL ETF 메가MGC커피 수령 완료 + PAIGE & CO MIZUTANI 2027 탁상달력 배송 대기"
pos = r.find(anchor)
assert pos >= 0
v60j_note = (
    "- **v60j (01/01 12:30 조랭이떡 아케이드 「스완 송 스팀 키 나눔 이벤트」 스팀 게임 키 수령 완료 · 당첨 29→30건 · 수령 16건 유지 · 기대수익 462,650원 유지)** — "
    "제이 님 지시(\"당첨 반영해\")로 30번째 확정 당첨을 반영했습니다. "
    "**30번째 당첨·수령 건** `조랭이떡 아케이드(joraeng_arcade)` 「스완 송 스팀 키 나눔 이벤트」 — 경품 `스완 송(Swan Song) 스팀 게임 키 1매`. "
    "`2026-12-31 21:55` Threads DM 수신 · `@joraeng_arcade`(조랭이떡의 쫀득한 게임리뷰 · 팔로워 37명) · 제이 님 Threads 직접 DM 수신 · `2027-01-01 12:25` 제이 님 캡처 전달. "
    "**스팀 키 DM 수령(비공개) · 스팀 등록 대기** — 키 문자열 원본은 공개 저장소에 기록하지 않았습니다. "
    "정확한 게임 타이틀 미확정(오르골 퍼즐 `Swan Song` vs `Vampire: The Masquerade – Swansong`)으로 **가격 미확정 → 기대수익 합산 제외**(0원), 스팀 등록 대기 건은 기존 중구청 네이버페이 쿠폰 등록 대기와 같은 기준으로 **수령 16건 유지**. "
    "`wins` 29→**30** · `resultChecked` 29→**30** · 당첨률 0.59→**0.61%**(30 / 4,882) · `received` 16 유지 · `expectedValue` **462,650원** 유지 · `entered` 4,882 유지. 캐시 토큰 `?v=60j`.\n"
)
r = r[:pos] + v60j_note + r[pos:]
rd.write_text(r, encoding="utf-8")

print(
    "data.json v60j 갱신 완료 — 기대수익", t["expectedValue"],
    "· 당첨", t["wins"], "· 당첨률", t["winRate"], "% · 수령", t["received"],
    "· 합계 검산", 462650,
)
