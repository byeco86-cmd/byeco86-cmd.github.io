# 레알 마드리드 매치보드 (PWA)

폰 홈 화면에 레알 마드리드 엠블럼 아이콘으로 추가해 앱처럼 쓰는 1페이지 매치보드.
https://byeco86-cmd.github.io/real-madrid/

## 화면

바이코 AI 오피스와 같은 모바일 앱 셸로 구성했습니다.

- **상단 앱바(고정)**: 엠블럼 + `레알 마드리드` + `● 2026-27 시즌 · KST`, 오른쪽에 새로고침(↻)·설치(📲)·다크모드(🌙/☀️)
- **하단 탭바(고정)**: 📅 일정 · ⚽ 결과 · 📰 뉴스 · 🏆 순위
- **일정 탭**: 다음 경기 히어로 카드(D-Day·상대·일시·구장·캘린더 추가·결과 복사) → 대회 필터(전체/라리가/UCL/코파 델 레이) → 다가오는 경기 → 최근 결과 3건
- **경기 카드를 누르면 바텀시트**: 일정은 구장·라운드·메모·캘린더, 종료 경기는 스코어·득점자·관중·**라인업 피치**
- **라인업(네이버 해축 스타일)**: 팀 전환 탭 → 포메이션(4-2-3-1 등) → 녹색 피치에 등번호 토큰과 선수명, 골⚽·도움👟·경고🟨·퇴장🟥·교체🔄 배지 → 후보선수/교체 명단(투입 시각·교체된 선수)
- 라이트/다크 테마를 `localStorage`(`rm_board_theme_v1`)에 저장. 첫 방문은 기기 설정을 따릅니다.

## 홈 화면에 추가하는 법 (안드로이드 크롬)

1. 폰 크롬에서 위 주소를 연다.
2. 상단 앱바의 **📲** 버튼을 누르고 **설치**를 고른다. (안내 시트가 뜨면 그 단계를 따라도 된다)
3. 홈 화면에 레알 마드리드 엠블럼 아이콘이 생기고, 열면 주소창 없는 전체 화면으로 뜬다.

아이폰은 사파리 → 공유 → **홈 화면에 추가**.

## 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 화면 전체(디자인·데이터·로직). 첫 화면은 내장 스냅샷으로 바로 뜬다. |
| `manifest.json` | PWA 설정 — 이름/아이콘/`start_url`·`scope` `/real-madrid/`, `standalone`, 테마 `#eef1f5` |
| `icon-192.png`·`icon-512.png` | 홈 화면 아이콘(엠블럼 + 남색 배경 + 금색 링) |
| `icon-512-maskable.png` | 안드로이드 마스크 아이콘용(여백 넓게) |
| `apple-touch-icon.png` | iOS 홈 화면 아이콘(180×180) |
| `sw.js` | 앱 껍데기 오프라인 캐시. 외부 API 요청은 건드리지 않는다. |

## 데이터

- **내장 스냅샷**: `mini-apps/real-madrid/app.py`의 `DEFAULT_DATA`(일정·결과·뉴스·순위)를 그대로 넣었다. 첫 화면은 이걸로 즉시 뜬다.
- **내장 라인업**: 최근 결과 5경기(아빌라·오사수나·아스널·빌바오·소시에다드)의 라인업을 ESPN summary API에서 그대로 받아 `LINEUPS` 객체에 넣었다(2026-12-19 조회). 선발 11명·포메이션·교체·골/도움/카드는 실측값이고, 팀별 골 합계가 최종 스코어와 일치하는 것을 확인했다. **감독 정보는 ESPN에 없어 표기하지 않는다.**
- **새로고침(↻)**: ESPN 공개 API에서 실시간으로 다시 받는다. 브라우저에서 CORS 허용(`access-control-allow-origin: *`).
  - 일정·결과: `site.api.espn.com/apis/site/v2/sports/soccer/{esp.1|uefa.champions|esp.copa_del_rey}/teams/86/schedule`
  - 순위: `site.api.espn.com/apis/v2/sports/soccer/{esp.1|uefa.champions}/standings`
  - 헤드라인: `site.api.espn.com/apis/site/v2/sports/soccer/esp.1/news`
  - 새 경기 득점자·라인업: `site.api.espn.com/apis/site/v2/sports/soccer/all/summary?event={id}`의 `keyEvents`·`rosters`
- 다가오는 경기 목록은 시작 시각 + 3시간이 지난 경기를 자동으로 걸러낸다(`pruneUpcoming()` / `mergeUpcoming()`). 같은 이유로 캐시 키(`K_DATA`·`K_TIME`·`K_AT`)는 `v2`다.
- **새로 받아온 종료 경기**를 누르면 그 자리에서 summary API를 호출해 `rosters`(포메이션·선발·교체 선수·골/카드 이벤트)를 파싱해 피치를 그린다. 라인업이 없는 경기는 **"라인업 정보 없음"**으로 표시한다.
- 실패해도 에러 화면 없이 마지막 데이터 + "마지막 업데이트" 시각을 보여 준다. 받은 데이터는 `localStorage`에 저장돼 오프라인에서도 첫 화면이 뜬다.

## 고칠 때

- 내장 스냅샷을 새로 만들려면 `mini-apps/real-madrid/app.py`의 `DEFAULT_DATA`를 `index.html`의 `EMBEDDED` 객체에 옮겨 적고 `base_updated`를 바꾼다.
- 내장 라인업을 새로 넣으려면 `EMBEDDED.results`의 각 경기에 `event_id`·`lg`를 적고, `LINEUPS`에 같은 id로 `{event, venue, att, teams:[{side, name, abbr, logo, formation, players:[{j,n,sn,pos,st,g,a,y,r,out,in,forName}]}]}`를 넣는다. `pos`는 ESPN 포지션 약어(G·CD-L·CD-R·LB·RB·LM·RM·CM·AM·AM-L·AM-R·F·CF-L·CF-R)를 쓰면 줄 배치가 자동으로 잡힌다.
- `sw.js`의 `CACHE` 버전(`rm-board-v3`)을 올리면 폰에 캐시된 옛 화면이 교체된다.
- 스타일은 `index.html` 안 `<style>` 한 곳에 있다(라이트/다크 토큰).
