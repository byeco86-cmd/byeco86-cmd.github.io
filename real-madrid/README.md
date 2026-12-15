# 레알 마드리드 매치보드 (PWA)

폰 홈 화면에 레알 마드리드 엠블럼 아이콘으로 추가해 앱처럼 쓰는 1페이지 매치보드.
https://byeco86-cmd.github.io/real-madrid/

## 홈 화면에 추가하는 법 (안드로이드 크롬)

1. 폰 크롬에서 위 주소를 연다.
2. 화면 위쪽 안내줄의 **[설치]** 버튼을 누르거나, 크롬 우측 상단 **⋮ → 홈 화면에 추가(앱 설치)** 를 누른다.
3. 홈 화면에 레알 마드리드 엠블럼 아이콘이 생기고, 열면 주소창 없는 전체 화면으로 뜬다.

아이폰은 사파리 → 공유 → **홈 화면에 추가**.

## 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 화면 전체(디자인·데이터·로직). 첫 화면은 내장 스냅샷으로 바로 뜬다. |
| `manifest.json` | PWA 설정 — 이름/아이콘/`start_url`·`scope` `/real-madrid/`, `standalone`, 테마 `#0c1324` |
| `icon-192.png`·`icon-512.png` | 홈 화면 아이콘(엠블럼 + 남색 배경 + 금색 링) |
| `icon-512-maskable.png` | 안드로이드 마스크 아이콘용(여백 넓게) |
| `apple-touch-icon.png` | iOS 홈 화면 아이콘(180×180) |
| `sw.js` | 앱 껍데기 오프라인 캐시. 외부 API 요청은 건드리지 않는다. |

## 데이터

- **내장 스냅샷**: `mini-apps/real-madrid/app.py`의 `DEFAULT_DATA`(일정·결과·뉴스·순위)를 그대로 넣었다. 첫 화면은 이걸로 즉시 뜬다.
- **새로고침(↻)**: ESPN 공개 API에서 실시간으로 다시 받는다. 브라우저에서 CORS 허용(`access-control-allow-origin: *`).
  - 일정·결과: `site.api.espn.com/apis/site/v2/sports/soccer/{esp.1|uefa.champions}/teams/86/schedule`
  - 순위: `site.api.espn.com/apis/v2/sports/soccer/{esp.1|uefa.champions}/standings`
  - 헤드라인: `site.api.espn.com/apis/site/v2/sports/soccer/esp.1/news`
  - 새 경기 득점자: `.../summary?event={id}` 의 `keyEvents`
- 실패해도 에러 화면 없이 마지막 데이터 + "마지막 업데이트" 시각을 보여 준다. 받은 데이터는 `localStorage`에 저장돼 오프라인에서도 첫 화면이 뜬다.
- 피클 앱 전용 `prompt:` 링크 대신 일반 웹에서도 되는 기능으로 바꿨다: **구글 캘린더에 일정 추가**(템플릿 링크)와 **최근 결과 복사**(카톡 공유용).

## 고칠 때

- 내장 스냅샷을 새로 만들려면 `mini-apps/real-madrid/app.py`의 `DEFAULT_DATA`를 `index.html`의 `EMBEDDED` 객체에 옮겨 적고 `base_updated`를 바꾼다.
- `sw.js`의 `CACHE` 버전(`rm-board-v1`)을 올리면 폰에 캐시된 옛 화면이 교체된다.
- 스타일은 `index.html` 안 `<style>` 한 곳에 있다(라이트/다크 자동).
