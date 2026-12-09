# 검증 기준 — bakerydemo를 Wagtail 8.1 · Django 6 · Python 3.12로

판을 올리기 **전에** 쓰는 완료 기준이다. 아래 넷이 모두 참이면 올리기가 끝난다. 올리는 동안 이 문서의 「목표」 · 「유지할 기능」 · 「완료 기준」 · 「변경 범위」는 바꾸지 않는다(바꿀 일이 생기면 사람이 정해 `notes/decisions.md`에 적고 고친다).

- 요청: `notes/request.md` · 지킬 기능: `notes/keep.md` · 테스트 설계: `TEST/checklist.md` · 문제: `notes/problems.md` · 판단: `notes/decisions.md`
- 「맞다」고 보는 값은 **2022년 원본이 실제로 낸 출력**이다(`TEST/AGENTS.md` §3). 원본 버그(`⚠원본 동작`)도 지킨다.

| 이 문서의 절 | 채우는 때 | 채우는 사람 |
|---|---|---|
| 목표 · 완료 기준 · 변경 범위 | 3부(지금) | Claude 초안 → 내가 읽고 받음 |
| 유지할 기능 표의 「테스트」 칸 · 「기준점 테스트 수」 | 4부 기능 고정 | `feature-tests` 스킬 |
| 하네스 점검 · 구멍 | 3부(지금), 테스트 기준점 태그 뒤 다시 | Claude 점검 → 내가 막을지 정함 |

## 1. 목표 — 올리기가 끝나면 참이 되는 것

| 구성 | 지금 (`.venv`, 태그 `legacy-start`) | 목표 (`.venv312`) |
|---|---|---|
| Python | 3.10.22 | 3.12.x (키트 3.12.16) |
| Django | 4.0.10 | 6.0.x |
| Wagtail | 2.16.3 | 8.1 |
| 부가 패키지 | wagtailfontawesome 1.1.4 · django-debug-toolbar 3.8.1 | 범위를 풀어 최신(해석 시험 기준 1.2.1 · 8.0.0) — `notes/decisions.md` PR6 |
| 그대로 두는 것 | — | 원본 `.venv`(Python 3.10 · Wagtail 2.16.3), 태그 `legacy-start`, 배포 의존성 · 배포 설정, 프런트 JS(jQuery · bootstrap.js) — `notes/decisions.md` P7 · F1 |

## 2. 유지할 기능 — 체크리스트 줄마다 테스트가 붙는다

「테스트」 칸 = `TEST/<파일>.py`와 그 안의 `test_<번호>_…` 테스트 수(2026-12-09 `feature-tests`가 채움). ★ = 올리기로 깨지기 쉬움, ⚠ = 원본 동작 유지.

| 번호 | 지킬 기능 (`TEST/checklist.md`) | 풀 문제 | 테스트 |
|---|---|---|---|
| M1 | ★ 위 메뉴 6개 · 순서 · 링크 · 현재 위치 | PR2 · PR11 |  `test_menu`: m1 ×3 |
| M2 | ☰ 단추가 메뉴 영역을 연다 (동작은 [수동]) | — |  `test_menu`: m2 |
| M3 | 빵 부스러기 — 홈 아닌 화면에만 | PR6 · PR11 |  `test_menu`: m3 ×2 |
| M4 | 404 화면 · 푸터 · ⚠ `/search` → 301 | PR6 |  `test_menu`: m4 ×3 |
| H1 | 홈 제목 · 소개 · 안내 링크 · 홍보 칸 | PR8 |  `test_home`: h1 |
| H2 | ★ 홈 세 칸의 하위 페이지(4 · 3 · 6개, 트리 순서) | PR11 |  `test_home`: h2 |
| B1 | 블로그 목록 발행일 최신순 · 날짜 · 글쓴이 | PR13 |  `test_blog`: b1 |
| B2 | ★ 태그로 거르기 · 빈 태그 · 없는 태그 302와 안내 · ⚠ 트리 순서 | PR9 |  `test_blog`: b2 ×4 |
| B3 | 쓰인 태그만 이름순 · ⚠ 끝 `/` 없는 링크 → 301 | PR9 |  `test_blog`: b3 |
| B4 | ★ 블로그 글 — 부제 · 글쓴이 · 날짜 · 본문 · 태그 | PR8 · PR13 |  `test_blog`: b4 |
| R1 | ★ 빵 목록 — 원산지 · 종류 · 첫 발행 최신순 | PR2 · PR3 |  `test_breads`: r1 |
| R2 | 빵 화면 — 원산지 · 종류 · 재료 칸 | PR3 |  `test_breads`: r2 ×2 |
| R3 | 빵 쪽 넘김 · ⚠ 쪽 하나인데 막대 | — |  `test_breads`: r3 ×2 |
| L1 | 매장 이름순 · 주소 · 지도 링크 · ⚠ Hof < Höfn | — |  `test_locations`: l1 |
| L2 | 요일별 영업시간 · Closed · noon | PR13 |  `test_locations`: l2 |
| L3 | 영업 중 문구 · 시각 경계 · ⚠ 화 · 목 늘 닫힘 | — |  `test_locations`: l3 |
| S1 | ★ 검색 결과 · 종류 이름 · 순서 · ⚠ 「Bread」 쌍점 없음 | PR5 · PR7 |  `test_search`: s1 |
| S2 | 빈 검색 · 결과 없음 안내 | PR5 |  `test_search`: s2 |
| S3 | ★ 검색어 조회 수 +1 · 쪽 넘김 | PR5 |  `test_search`: s3 ×2 |
| C1 | ★ 문의 보내기 → 감사 화면 · 저장 · 메일 | PR10 |  `test_contact`: c1 ×2 |
| C2 | 빈 칸 · 틀린 메일 → 저장 안 됨 | PR10 |  `test_contact`: c2 |
| G1 | ★ 갤러리 그림 11개 · 제목 순서 · 열림 | PR11 |  `test_gallery`: g1 |
| G2 | 소개 화면 | PR8 |  `test_gallery`: g2 |
| A1 | ★ `/api/v2/pages/` 키 · 값 · 순서 · ⚠ limit 20 | PR12 |  `test_api`: a1 ×3 |
| A2 | ★ 종류로 거르기 · ⚠ `fields` 거부 | PR12 |  `test_api`: a2 |
| A3 | ★ 페이지 하나 · 그림 목록 · 404 | PR12 |  `test_api`: a3 ×2 |
| D1 | ★ 예제 데이터 수 — 페이지 31 · 그림 37 · 모음 4 · 태그 13 · 문의 1 | PR8 |  `test_data`: d1 |
| D2 | ★ 실제 DB를 올린 뒤 수가 올리기 전과 같다 (명령으로 확인) | PR5 · PR8 | 테스트 아님 — 4부 실제 DB 올리기 |

- 기준점 테스트 수(`Ran N tests`): **42** — 원본(`.venv`)에서 `Ran 42 tests … OK`(2026-12-09). 올린 뒤 이 수보다 줄면 안 된다. 테스트 파일 10개 · 기대값 `TEST/expected/*.json` 42개.
- 일부러 깨 보기: 35개 넣어 35개 잡음 — `notes/feature-tests.md`

## 3. 완료 기준 — 내가 돌릴 명령과 기대하는 결과

명령은 저장소 맨 위 `bakerydemo\`의 명령 창(PowerShell)에서 친다.

| # | 완료 조건 (교안 4개) | 명령 | 기대하는 결과 |
|---|---|---|---|
| 1 | 목표 판으로 돈다 | `.\.venv312\Scripts\python.exe --version` | `Python 3.12.…` |
| | | `.\.venv312\Scripts\python.exe -m pip show wagtail django` | `Version: 8.1…` · `Version: 6.0.…` |
| | | `.\.venv312\Scripts\python.exe manage.py check` | `System check identified no issues (0 silenced).` |
| | | `.\.venv312\Scripts\python.exe manage.py makemigrations --check --dry-run` | `No changes detected` |
| 2 | 유저 기능이 그대로다 | `.\.venv312\Scripts\python.exe manage.py test TEST` | `OK`, `Ran N tests`의 N ≥ 기준점 테스트 수, 건너뛴 테스트 0 |
| | | `git diff <테스트 기준점 태그> -- TEST` | 아무것도 나오지 않는다 |
| | | 서버(`.venv312`)를 켜고 `notes/keep.md`의 화면을 다시 본다 · ☰ 메뉴(M2) | 원본 화면과 같다 |
| 3 | API · 데이터가 그대로다 | (2의 `TEST.test_api` · `TEST.test_data`) | A1–A3 · D1 통과 |
| | | 실제 DB를 올리기 전후 페이지 · 그림 수 (4부 실제 DB 올리기) | 같다 — `..\bakerydemodb.before`가 남아 있다 |
| 4 | 기준점과 결과가 커밋되어 있다 | `git log --oneline` · `git tag` | 하네스 태그 · 테스트 기준점 태그 · 올린 커밋이 있다 |
| | | `git status` | 남은 변경이 없다 |
| + | 원본이 그대로다 | `py -3.12 ..\setup\kituv.py pip list -p .venv` | wagtail 2.16.3 · django 4.0.10 |

## 4. 변경 범위 — 고쳐도 되는 파일과 고치면 안 되는 파일

| 구분 | 파일 · 폴더 | 언제 · 누가 |
|---|---|---|
| **고친다** | `requirements/base.txt` · `runtime.txt` | 4부 올리기, 물은 뒤 |
| **고친다** | `bakerydemo/settings/base.py` · `bakerydemo/settings/dev.py` · `bakerydemo/urls.py` · `bakerydemo/api.py` | 4부 올리기 (PR2 · PR4 · PR6 · PR7) |
| **고친다** | `bakerydemo/*/models.py` · `bakerydemo/base/blocks.py` · `bakerydemo/base/wagtail_hooks.py` · `bakerydemo/search/views.py` · `bakerydemo/*/templatetags/*.py` · `bakerydemo/base/management/commands/load_initial_data.py` | 4부 올리기 (PR2 – PR5 · PR11) |
| **고친다** | `bakerydemo/*/migrations/` — 옛 파일의 import 경로(PR2)와 새 마이그레이션 파일 | 4부 올리기 |
| **고친다** | `bakerydemo/templates/` | 판 변화로 깨진 곳만 (PR6 · PR9 · PR10 · PR11). 유저가 보는 글자 · 순서는 원본 그대로 |
| **쓴다** | `notes/` (analysis · review · decisions · report) | 언제든 |
| **쓴다(한 번)** | `TEST/` 테스트 · `TEST/expected/` 기대값 | 4부 기능 고정에서 `feature-tests`만. 테스트 기준점 태그 뒤로는 고치지 않는다 |
| **고치지 않는다** | `TEST/` 전부 (기준점 태그 뒤) · `TEST/AGENTS.md` · `TEST/checklist.md` | — |
| **고치지 않는다** | `requirements/production.txt` · `bakerydemo/settings/production.py` · `bakerydemo/static/` (jQuery · bootstrap.js · CSS) | `notes/decisions.md` P7 · F1 |
| **고치지 않는다** | `.venv/` · `bakerydemodb`(실제 DB 올리기를 따로 맡길 때만) · `bakerydemo/media/` · `bakerydemo/base/fixtures/` | — |
| **고치지 않는다** | `..\setup\` · `..\.tools\` · `..\optional-skills\` · `.claude/skills/upgrade-wagtail/`(고정본) · `modernize-챌린지.html` | — |
| **고치지 않는다(묻고만)** | `CLAUDE.md` · `.claude/` · 이 문서 | 사람이 정할 때만 |

## 5. 하네스 점검 — 구멍과 막을 규칙 (2026-12-09)

`CLAUDE.md` · `.claude/settings.json` · `.claude/settings.local.json`을 읽고 다섯 가지를 점검했다. 막을지는 내가 정했다(`notes/decisions.md` 하네스 점검 줄).

| # | 정한 것 |
|---|---|
| H1 · H2 | **막음(2026-12-09, 기능 고정 직후)** — `settings.json` deny: `Edit(/TEST/**)`, 셸의 `*TEST/expected*` · `*TEST\expected*` · `*CAPTURE_EXPECTED*`, `git checkout … -- TEST` · `git restore …TEST…`. `Edit(/TEST/**)`는 ask에서 뺐다 |
| H3 | **막음(2026-12-09)** — `settings.json` deny: `.venv` 의 `pip.exe` · `--python .venv`, `settings.local.json` deny: `kituv.py pip install|uninstall … -p .venv …`(인자 순서 무관) |
| H4 | **막음(2026-12-09)** — `settings.json` deny: `manage.py flush` · `loaddata` · `load_initial_data`. `migrate`는 ask 유지 |
| H5 | 테스트 기준점 때 §2 「기준점 테스트 수」를 채운다 |
| H6 | 구멍 없음 |
| H7 | 그대로 둔다(위험 낮음) |

| # | 점검 | 지금 상태 | 구멍 (근거) | 막을 규칙 (제안) |
|---|---|---|---|---|
| H1 | 기대값 파일을 고칠 길이 남았나 — 편집 도구 | `Edit(/TEST/**)`가 **ask** (`.claude/settings.json` ask) | 기준점 전에는 의도된 상태(`notes/decisions.md` 권한 2줄). 기준점 뒤에도 ask로 남으면 확인 창에서 「Yes」 한 번으로 고쳐진다 | 테스트 기준점 태그 뒤 `deny`에 `Edit(/TEST/**)` |
| H2 | 기대값 파일을 고칠 길 — **명령으로 쓰기** | 규칙 없음 → 기본 동작은 묻기 | `Edit` 규칙은 셸을 막지 않는다. `Set-Content TEST\expected\…` · `Out-File` · `Copy-Item … TEST\…` · `python -c "open('TEST/…','w')"` · `git checkout <커밋> -- TEST` · `git restore TEST` 가 확인 창 「Yes」 하나로 통과한다 | 기준점 뒤 `deny`: `PowerShell(*TEST\\expected*)` · `PowerShell(*TEST/expected*)` · `Bash(*TEST/expected*)` · `Bash(git checkout * -- TEST*)` · `PowerShell(git checkout * -- TEST*)` · `Bash(git restore*TEST*)` · `PowerShell(git restore*TEST*)` — 단, 읽기(`Get-Content TEST\expected\…`)도 막히므로 읽기는 Read 도구로 한다 |
| H3 | 원본 `.venv`를 바꿀 길이 남았나 | `Edit(/.venv/**)` deny · `.venv` python의 `-m pip install` deny · `kituv.py pip install … -p .venv` deny(local) | 막지 않은 꼴: `.venv\Scripts\pip.exe install …` · `kituv.py pip install -p .venv …`(인자 순서가 다름) · `uv pip install --python .venv` — 셋 다 `*pip install*` **ask**에 걸려 확인 창은 뜬다 | `deny`에 `PowerShell(*.venv\\Scripts\\pip*)` · `Bash(*.venv/Scripts/pip*)` · `PowerShell(*kituv.py pip install*-p .venv *)` · `PowerShell(*--python .venv *)` 등. 또는 ask로 두고 확인 창에서 `.venv`(312 아님)인지 내가 본다 |
| H4 | 실제 DB를 바꿀 길이 남았나 | `Edit(/bakerydemodb)` · 지우기 · 옮기기 · 덮어쓰기 deny, `manage.py migrate` ask | 기본 설정의 DB가 `bakerydemodb`라, `.venv312`로 `manage.py migrate` · `load_initial_data` · `loaddata` · `flush` · `shell`을 돌리면 실제 DB가 바뀐다. migrate만 ask에 명시돼 있고 나머지는 기본 묻기다 | `deny`에 `*manage.py flush*` · `*manage.py loaddata*` · `*manage.py load_initial_data*`. migrate는 ask 유지(4부 실제 DB 올리기에 필요) — 확인 창에서 `..\bakerydemodb.before`가 있는지 먼저 본다 |
| H5 | 「됐다」를 무엇으로 확인하나 | 위 §3 완료 기준 · 테스트 수 칸 | `Ran N tests`의 기준 N이 아직 없다 → 테스트를 지운 뒤 「통과」해도 모른다. `manage.py test TEST`는 건너뛴 테스트(skip)도 OK로 센다 | 테스트 기준점 때 §2 「기준점 테스트 수」를 채우고, 완료 확인에서 N과 `skipped=0`을 본다 |
| H6 | 커밋에 셋업 파일이 끼지 않나 | `.gitignore` · `.git/info/exclude` | 끼지 않음 — `git status --ignored`: `.venv/` · `bakerydemodb` · `bakerydemo/media/images/` · `bakerydemo/media/original_images/`(media 안 `.gitignore`) · `.claude/settings.local.json` · 교안 HTML 모두 무시. `.venv312`도 `.venv*/` 규칙으로 무시. 원본 실측에 쓴 DB 복사본 · 스크립트는 저장소 밖(scratchpad) | 없음. 다만 실측 때 원본이 렌디션 그림을 `bakerydemo/media/images/`에 새로 만들었다(git 무시, 화면 영향 없음) |
| H7 | (덧) 허용한 명령이 다른 일을 하나 | `manage.py test*`가 allow | `manage.py testserver`도 이 꼴에 맞는다 — 픽스처를 테스트 DB에 넣고 서버를 띄운다(실제 DB는 안 바꿈) | 낮음. 필요하면 allow를 `manage.py test TEST*` · `manage.py test`로 좁힌다 |
