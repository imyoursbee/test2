# 판단 기록 — 내가 정한 것

한 줄에 판단 하나, 까닭과 함께 적는다. 근거 줄은 `notes/gap.md` · `notes/problems.md`의 번호다.

| 날짜 | 번호 | 판단 | 까닭 |
|---|---|---|---|
| 2026-12-09 | 셋업 | 셋업 점검의 `[실패] git status에 바뀐 파일` 1줄은 그대로 둔다 | 실패 원인이 내가 만들게 한 `.claude/` · `TEST/` 파일이다. 셋업 자체는 모두 통과했다 |
| 2026-12-09 | PR4 | `modeladmin` 메뉴 묶음을 Wagtail 기본 **스니펫 뷰셋**(`SnippetViewSet` · `SnippetViewSetGroup`)으로 옮긴다 | 외부 패키지를 늘리지 않아 다음 판 올리기가 쉽다. 관리 화면은 범위 밖이라 유저 기능에는 영향이 없다 |
| 2026-12-09 | P7 · K11 | 배포용 의존성(`requirements/production.txt`)과 배포 설정(`settings/production.py`)은 **이번에 올리지 않는다** | 로컬 유저 기능과 테스트에 쓰이지 않아 로컬에서 검증할 수 없다. `requirements/base.txt`만 올린다 |
| 2026-12-09 | F1 | jQuery 1.12.4 · bootstrap.js 3.3.7 · html5shiv · respond는 **이번에 바꾸지 않는다** | 정적 파일이라 올리기를 막지 않고, ☰ 메뉴(M2)도 그대로 동작한다. 프런트 교체는 판 올리기를 끝낸 뒤 다음 작업으로 한다 |
| 2026-12-09 | 권한 | allow = git 조회 · `notes/` 쓰기 · 테스트 · 점검 · 판 조회, ask = 패키지 설치 · 가상환경 만들기 · 의존성 · 하네스 · `TEST/` 편집 · migrate · update_index · runserver, deny = git 기록 바꾸기 · 원본 `.venv` · 실제 DB · 교안 · 재귀 삭제. 공용은 `.claude/settings.json`, 키트 경로는 `.claude/settings.local.json` | 커밋 · 태그는 내가 하고, 원본 환경과 실제 DB는 되돌리기 어렵다 |
| 2026-12-09 | 권한 | `TEST/` 잠금(deny)은 **테스트 기준점 태그 뒤**에 건다. 그때까지는 ask | 지금 막으면 4부에서 `feature-tests`가 원본 실측 기대값을 `TEST/expected/`에 쓸 수 없다 |
| 2026-12-09 | 스킬 | 모듈 스킬 `review-diff` · `analyze-cause`를 이 저장소에 맞게 옮기고, 공개 스킬은 `upgrade-wagtail`만 고정본 그대로 복사한다 | 리뷰는 다른 눈이, 막힐 때는 고치기 전에 원인부터 — `fix-issue`가 둘을 부른다. `upgrade-wagtail`은 릴리스 노트 확인용(커밋 · 테스트 고치기 지시는 따르지 않음). `diagnosing-bugs` · `code-review`는 역할이 겹치고, `tdd` · `grilling` · `codebase-design`은 판 올리기에 쓰임이 적다 |
| 2026-12-09 | 하네스 점검 | 구멍 H3(원본 `.venv`에 다른 꼴로 설치) · H4(실제 DB를 `flush` · `loaddata` · `load_initial_data`로 바꾸기)를 지금 deny로 막는다. H1 · H2(TEST)는 테스트 기준점 태그 뒤, H7은 그대로 | 원본 환경과 실제 DB는 되돌리기 어렵다. `migrate`는 4부 실제 DB 올리기에 필요해 ask로 둔다 |
| 2026-12-09 | 태그 | 하네스 커밋의 태그 이름은 `harness-v1`, 테스트 기준점은 따로 `tests-baseline` | 하네스를 고치면 `harness-v2`로 이어 단다 |
| 2026-12-09 | 진행 방식 | 이제부터 Claude가 묻지 않고 끝까지 진행한다. 판단이 필요하면 추천안으로 정하고 이 표에 적는다. 단 권한 파일의 deny(커밋 · 태그 등)는 풀지 않는다 | 사용자 지시(2026-12-09) |
| 2026-12-09 | M3 테스트 | 일부러 깨 보기에서 놓친 M3(빵 부스러기 깊이 경계)에 섹션 화면 테스트를 더하고 원본에서 기대값을 기록한다 | 기준점 태그 전이라 테스트를 더할 수 있다. 스킬 규칙(「제안만」)보다 위의 진행 방식을 따랐다 |
| 2026-12-09 | TEST 잠금 | H1 · H2(TEST 편집 · 명령으로 쓰기)를 기준점 태그를 기다리지 않고 지금 막는다 | 테스트 42개 · 기대값이 원본에서 모두 통과해 더 고칠 일이 없다. 커밋 · 태그는 git이 하므로 잠금과 무관하다 |
| 2026-12-09 | 올리기 모드 | `fix-issue`는 **안정성(safe)** 모드로 한다 | 처음 올리는 길이고 막는 문제 5개가 얽혀 있어, 단계마다 어디서 깨졌는지 보이는 쪽이 낫다 |
| 2026-12-09 | DB 백업 위치 | 실제 DB 백업을 `..\bakerydemodb.before` 대신 저장소 안 git 무시 폴더 `data/bakerydemodb.before`에 둔다 | 이 세션의 보안 설정이 저장소 밖 쓰기를 막았다. `/data`는 `.gitignore`에 있어 커밋되지 않는다 |
| 2026-12-09 | PR6 변경 | `wagtailfontawesome`을 **뺀다**. 유저 화면이 쓰던 Font Awesome 4.7 CSS · 글꼴(패키지와 같은 파일)을 `bakerydemo/static/wagtailfontawesome/`에 두고 `head.html`이 같은 주소로 링크한다 | 1.2.1도 `pkg_resources`와 `wagtail.core.hooks`를 import해 Wagtail 8.1에서 시작부터 실패한다. 화면의 HTML 주소 · 아이콘은 원본과 같다. 관리 화면의 fa 아이콘은 범위 밖. `CONTRACT.md`의 「static 고치지 않음」에서 이 글꼴 파일만 예외 |
| 2026-12-09 | 예제 데이터 | `bakerydemo/base/fixtures/bakerydemo.json`을 새 스키마로 **다시 뽑는다** — 원본 코드로 임시 DB에 적재 → `.venv312`로 migrate → 같은 모델만 dumpdata | 2019년 스키마 픽스처가 8.1에서 적재되지 않는다(`wagtailsearch.query`, `GroupPagePermission.permission_type`). 손으로 고치지 않고 Wagtail 마이그레이션이 변환했다. 값은 같다(모델별 수 · 본문 블록 비교), 관리용 기본 페이지 권한만 6 → 7(Wagtail 0084). `CONTRACT.md`의 「fixtures 고치지 않음」 예외 |
| 2026-12-09 | 검색 기록 (7번) | 실제 DB의 검색 기록을 **살린다** — `base/migrations/0008_copy_search_queries.py`가 옛 표 → 새 표로 복사한다 | 6.0부터 `wagtailsearchpromotions.0004_copy_queries`가 아무 일도 하지 않아, 2.16 → 8.1 한 번에 올리면 검색 기록 3건 · 일별 조회 3건이 사라졌다(임시 DB 리허설에서 0건). 완료 조건 「DB 데이터 그대로」 |
| 2026-12-09 | S1 (⚠원본 동작 변경) | **미결 — 사람이 정한다.** 추천: 기대값에서 「Bread Bagel」을 뺀다(`notes/analysis-search-s1.md` B안) | 원본 SQLite 검색이 그림 id 39(「Rye Bread」)와 Bagel 페이지 id 39를 혼동한 버그를 새 판이 고쳤다. `TEST/`는 잠겨 있어 Claude는 고치지 않았다 |
| 2026-12-09 | PR6 | `wagtailfontawesome`와 `django-debug-toolbar`의 범위를 풀어 **최신**으로 올린다(해석 시험 기준 1.2.1 · 8.0.0) | 옛 범위(1.1.4 · 3.8.1)는 `pkg_resources` 의존과 Django 6 호환이 불확실하다. 최신은 Wagtail 8.1 · Django 6.0과 함께 해석됐다 |
