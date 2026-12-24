#!/usr/bin/env python3
"""v60b 후속 — 톤28 배송지 DM 발송 완료(2026-12-24 15:59 KST · 피인턴 @5ho7 · 캡처 검증) 반영

- 톤28 새벽크림 상태: '발송 진행 중' → 'DM 발송 완료 (2026-12-24 15:59 KST) · 배송 대기'
- 아누아(@anua_kr) 회신 메모: 5호 보고 '배송지 취합 후 차주 내 발송' vs 캡처 미리보기
  '정보 전달해 주셔서 감사합니다! 💌 금주 ...' — 차주/금주 표현 차이 참고 표기
- 카운트 변동 없음: 누적 4,882건 · 당첨 19건(0.39%) · 기대수익 169,000원 · 수령 8건...
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))

assert d["version"] == "v60b"
d["updatedAt"] = "2026-12-24 16:00"

OLD_TON = "배송지 DM 발송 승인 완료 · 피인턴(@5ho7) 발송 진행 중 · 배송 대기"
NEW_TON = "배송지 DM 발송 완료 (2026-12-24 15:59 KST · 피인턴(@5ho7) · 캡처 검증) · 배송 대기"

OLD_ANUA = "12/24 09:57 @anua_kr '배송지 취합 후 차주 내 발송' 회신 · 발송 대기"
NEW_ANUA = (
    "12/24 09:57 @anua_kr 회신 — 5호 보고 '배송지 취합 후 차주 내 발송' · "
    "캡처 미리보기 '정보 전달해 주셔서 감사합니다! 💌 금주 ...' (차주/금주 표현 차이 있음) · 발송 대기"
)

OLD_ANUA_TAIL = "12/24 09:57 @anua_kr '배송지 취합 후 차주 내 발송' 회신 · 발송 대기 중이라 수령은 그대로입니다."
NEW_ANUA_TAIL = (
    "12/24 09:57 @anua_kr 회신('배송지 취합 후 차주 내 발송' · 캡처 미리보기 "
    "'정보 전달해 주셔서 감사합니다! 💌 금주 ...' — 차주/금주 표현 차이 있음)으로 발송 대기 중이라 수령은 그대로입니다."
)

a = d["stats"]["awards"]
t = d["stats"]["tracking"]

assert a["note"].count(OLD_TON) == 1 and a["note"].count(OLD_ANUA) == 1
assert t["note"].count(OLD_TON) == 1 and t["note"].count(OLD_ANUA) == 2 and t["note"].count(OLD_ANUA_TAIL) == 1

a["note"] = a["note"].replace(OLD_TON, NEW_TON, 1).replace(OLD_ANUA, NEW_ANUA, 1)
t["note"] = (
    t["note"]
    .replace(OLD_TON, NEW_TON, 1)
    .replace(OLD_ANUA_TAIL, NEW_ANUA_TAIL, 1)
    .replace(OLD_ANUA, NEW_ANUA, 1)
)
# 톤28 tail 문구도 '배송 대기 전' → '배송 대기 중'으로 맞춤
assert "톤28 새벽크림은 공식몰 정상가 42,000원을 기대수익에 더했고, 배송 대기 전이라 수령은 8건 그대로입니다." in t["note"]
t["note"] = t["note"].replace(
    "톤28 새벽크림은 공식몰 정상가 42,000원을 기대수익에 더했고, 배송 대기 전이라 수령은 8건 그대로입니다.",
    "톤28 새벽크림은 공식몰 정상가 42,000원을 기대수익에 더했고, 12/24 15:59 KST 배송지 DM 발송 완료 · 배송 대기 중이라 수령은 8건 그대로입니다.",
    1,
)
assert "발송 진행 중" not in json.dumps([a, t], ensure_ascii=False)
assert "DM 발송 완료 (2026-12-24 15:59 KST" in t["note"] and "DM 발송 완료 (2026-12-24 15:59 KST" in a["note"]

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- README.md ----
rd = ROOT / "README.md"
r = rd.read_text(encoding="utf-8")
old_r = "배송지 DM 발송 승인 · 피인턴 `@5ho7` 발송 진행 중 · 배송 대기"
new_r = "배송지 DM 발송 완료(피인턴 `@5ho7` · 12/24 15:59 KST · 캡처 검증) · 배송 대기"
assert r.count(old_r) == 1
r = r.replace(old_r, new_r, 1)
rd.write_text(r, encoding="utf-8")

print("v60b 후속 갱신 완료 — updatedAt", d["updatedAt"], "· wins", t["wins"], "· expectedValue", t["expectedValue"])
