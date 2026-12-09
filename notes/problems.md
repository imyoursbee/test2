# 풀 문제 — 차이 분석에서 고른 것

`notes/gap.md`의 33줄 가운데 **올리기를 막는 줄**과 **`notes/keep.md`의 기능을 깨뜨릴 수 있는 줄**만 문제로 올렸다. 나머지는 맨 아래 「올리지 않은 줄」에 이유와 함께 모았다.

- 문제마다: 문제(무엇이 막나 · 무엇이 깨질 수 있나) · 근거(`gap.md`의 줄 번호, 파일:줄) · 완료 상태(풀렸다고 볼 상태) · 확인 방법(내가 열 화면이나 실행할 명령)
- 명령은 저장소 맨 위 `bakerydemo\`의 명령 창에서 친다. `.venv312`는 4부에서 새로 만들 Python 3.12 가상환경이다.
- 기능 번호(B2 · S1 …)는 `TEST/checklist.md`, 테스트 명령 `manage.py test TEST.…`는 4부 「기능 고정」 뒤에 생긴다.
- 이 문서는 초안이다. 무엇을 풀지는 내가 고른다.

## 한눈에

| # | 문제 | 종류 | gap.md 근거 | 지키는 기능 | 함께 풀어야 하는 것 |
|---|---|---|---|---|---|
| PR1 | Python · Django · Wagtail 판 사슬 | 막음 | P1 · P2 · P3 | 전부 | PR2–PR5 |
| PR2 | `wagtail.core` 모듈 경로 | 막음 | K1 | 전부 | PR1 |
| PR3 | 편집 패널 이름 (`*Panel` · `edit_handlers`) | 막음 | K2 | 전부 | PR1 |
| PR4 | `modeladmin` 제거 | 막음 | K3 | 전부(시작) | PR1 |
| PR5 | 검색 기록 모델 `Query` 이동 | 막음 | K4 · D2 | S1–S3 · D2 | PR1 · PR7 · PR8 |
| PR6 | 부가 패키지 — 아이콘 글꼴 · 디버그 툴바 | 깨질 수 있음 | P4 · P5 · F2 | M3 · M4 · 전부 | PR1 |
| PR7 | 검색 설정 · 검색 백엔드 | 깨질 수 있음 | K5 · T6 | S1 | PR5 |
| PR8 | 본문(StreamField) JSON 변환 · 데이터 마이그레이션 | 깨질 수 있음 | D1 · D3 · T2 | B4 · H1 · G2 · D1 · D2 | PR5 |
| PR9 | 블로그 태그 화면 (`@route`) | 깨질 수 있음 | K6 | B2 · B3 | — |
| PR10 | 문의 폼 (`AbstractEmailForm`) | 깨질 수 있음 | K7 | C1 · C2 | — |
| PR11 | 페이지 트리 · 그림 순서 · 렌디션 | 깨질 수 있음 | T1 · T3 · T4 · D4 | M1 · M3 · H2 · G1 | — |
| PR12 | 외부 연동 API 응답 | 깨질 수 있음 | §3 「외부 연동 API」 · P2 | A1–A3 | PR1 |
| PR13 | 날짜 · 시각 표기 | 깨질 수 있음 | K9 | B1 · B4 · L2 | — |

**서로 얽힌 것:** PR1–PR5는 하나라도 남으면 목표 판에서 서버도 테스트도 뜨지 않는다 — **한 번에 함께 푼다.** PR5 · PR7 · PR8은 모두 실제 DB의 마이그레이션에 걸려 있어, 실제 DB 올리기(4부)에서 함께 확인한다. PR6은 PR1의 설치 목록을 정할 때 같이 정한다.

---

## 막는 문제 — 풀지 않으면 목표 판에서 뜨지 않는다

### PR1 Python · Django · Wagtail 판 사슬
- **문제:** Django 6.0은 Python 3.12 이상만 받고, Wagtail 8.1은 Django 5.2 이상 · Python 3.11 이상만 받으며, 지금의 Wagtail 2.16은 Django 4.0 · Pillow 10 미만에 묶여 있다. 하나만 먼저 올릴 수 없다.
- **근거:** gap.md P1 · P2 · P3 — `requirements/base.txt:1` `Django>=4.0,<4.1`, `:3` `wagtail>=2.16,<2.17`, `runtime.txt:1` `python-3.10.2`, 해석 시험 [해석-3.10] · [해석-사슬], 공식 지원 표 [문서-표]
- **완료 상태:** `.venv312`에 Python 3.12.x · Django 6.0.x · Wagtail 8.1이 깔려 있고 충돌이 없다. `requirements/base.txt`가 그 범위를 적는다. 원본 `.venv`는 그대로다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe --version` → `Python 3.12.…`
  - `.\.venv312\Scripts\python.exe -m pip show wagtail django` → `Version: 8.1…` · `Version: 6.0.…`
  - `py -3.12 ..\setup\kituv.py pip check -p .venv312` → 충돌 없음
  - `py -3.12 ..\setup\kituv.py pip list -p .venv` → 여전히 Wagtail 2.16.3 · Django 4.0.10

### PR2 `wagtail.core` 모듈 경로
- **문제:** 3.0에서 `wagtail.core`가 `wagtail`로 옮겨졌다. 설정 · URL · 모델 · 태그 · 검색 뷰 · 관리 명령 · **옛 마이그레이션**이 옛 경로를 써서 시작부터 실패한다.
- **근거:** gap.md K1 — `bakerydemo/settings/base.py:60` · `urls.py:9` · `base/models.py:16-17` · `blog/models.py:14-15` · `breads/models.py:10-11` · `locations/models.py:9,11` · `search/views.py:5` · `base/blocks.py:3` · `base/templatetags/navigation_tags.py:3` · `base/management/commands/load_initial_data.py:8` · `*/migrations/*.py`, [문서-3.0] (`wagtail updatemodulepaths`)
- **완료 상태:** 앱 코드와 마이그레이션에 `wagtail.core`가 남지 않고, `manage.py check`가 통과한다.
- **확인 방법:**
  - 편집기 검색: `bakerydemo\` 아래 `wagtail.core` → 0건
  - `.\.venv312\Scripts\python.exe manage.py check` → `System check identified no issues`

### PR3 편집 패널 이름
- **문제:** `wagtail.admin.edit_handlers`가 `wagtail.admin.panels`로 바뀌고 `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel`이 `FieldPanel`로 합쳐졌다. 관리 화면용 코드지만 모델 파일을 읽는 순간 실패해 유저 화면까지 막는다.
- **근거:** gap.md K2 — `base/models.py:8-14,19` · `blog/models.py:13,16,18,38` · `breads/models.py:7-8,14` · `locations/models.py:10,13`, [문서-3.0]
- **완료 상태:** 옛 패널 이름과 `edit_handlers`가 남지 않고, 모델을 읽어도 오류가 없다. 편집 화면의 칸 구성은 이 챌린지 범위 밖이다.
- **확인 방법:**
  - 편집기 검색: `edit_handlers` · `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel` → 0건
  - `.\.venv312\Scripts\python.exe manage.py check` → 문제 없음

### PR4 `modeladmin` 제거
- **문제:** 6.0에서 `wagtail.contrib.modeladmin`이 없어졌다. 앱이 시작할 때 `wagtail_hooks.py`를 읽으므로 관리 화면만이 아니라 사이트 전체가 뜨지 않는다. 고칠 길은 둘이다 — 스니펫 뷰셋으로 옮기기, 외부 패키지 `wagtail-modeladmin` 쓰기. **→ 정함(2026-12-09): 스니펫 뷰셋(`notes/decisions.md` PR4)**
- **근거:** gap.md K3 — `bakerydemo/base/wagtail_hooks.py:1-2,71-72` · `settings/base.py:57`, [문서-6.0]
- **완료 상태:** `modeladmin` import가 없고 관리 메뉴 묶음이 스니펫 뷰셋으로 옮겨졌으며, 서버가 뜬다. `settings/base.py`의 `wagtail.contrib.modeladmin`도 빠졌다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py check` → 문제 없음
  - 서버를 켜고(`.\.venv312\Scripts\python.exe manage.py runserver 8040`) `/` → 「Welcome to the Wagtail Bakery!」

### PR5 검색 기록 모델 `Query` 이동
- **문제:** 6.0에서 `wagtail.search.models.Query`가 `wagtail.contrib.search_promotions`로 옮겨졌다. 검색 뷰가 검색할 때마다 이 모델로 조회 수를 남겨서, 옛 경로면 검색 화면이 뜨지 않는다. 실제 DB의 검색 기록(예제 데이터 query 3건 · 일별 조회 3건)이 새 표로 옮겨지는지도 모른다(추측).
- **근거:** gap.md K4 · D2 — `bakerydemo/search/views.py:6,38-41` · `settings/base.py:44`(`search_promotions`는 이미 설치 목록에 있다) · `bakerydemo/base/fixtures/bakerydemo.json`, [문서-6.0]
- **완료 상태:** 검색 화면이 뜨고, 같은 말을 두 번 검색하면 조회 수가 2 는다. 실제 DB를 올린 뒤 검색 기록 건수가 올리기 전과 같다(또는 버린다면 내가 정해 `notes/decisions.md`에 적었다).
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_search` → S1 · S2 · S3 통과
  - 브라우저 `/search/?q=Anpan` → 「Bread Anpan」
  - 4부 실제 DB 올리기: 복사본에서 올리기 전후 검색 기록 건수 비교

## 기능을 깨뜨릴 수 있는 문제 — 뜨더라도 유저 결과가 달라질 수 있다

### PR6 부가 패키지 — 아이콘 글꼴 · 디버그 툴바
- **문제:** 지금 범위(`wagtailfontawesome<1.2` · `django-debug-toolbar<4`)는 해석 시험에서 막히지 않았지만 Django 6에서 돌아가는지 모른다(추측). `wagtailfontawesome` 1.1.4는 `pkg_resources`를 써서, 원본이 `setuptools==81.0.0`을 고정해 둔 이유로 보인다. 아이콘 CSS가 빠지면 푸터 아이콘과 빵 부스러기의 집 아이콘이 사라지고, 툴바가 깨지면 모든 화면이 깨진다.
- **근거:** gap.md P4 · P5 · F2 — `requirements/base.txt:4-5` · `templates/includes/head.html:30-31` · `templates/includes/footer.html` · `templates/tags/breadcrumbs.html` · `settings/base.py:66,78` · `urls.py:5,24` · `setup/lock-2022.txt` 2줄 주석 · [해석-범위유지] · [해석-목표](1.2.1 · 8.0.0이면 해석됨)
- **정함(2026-12-09):** 두 패키지 모두 범위를 풀어 최신으로 올린다(`notes/decisions.md` PR6).
- **완료 상태:** `requirements/base.txt`가 `wagtailfontawesome` · `django-debug-toolbar`의 최신 범위(해석 시험 기준 1.2.1 · 8.0.0)를 적고, `.venv312`에서 서버가 뜨며 아이콘이 보인다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py check` → 문제 없음
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_menu` → M3 · M4 통과
  - 브라우저: 푸터의 GitHub · Twitter · 링크 아이콘, 빵 부스러기의 집 아이콘이 원본처럼 보인다

### PR7 검색 설정 · 검색 백엔드
- **문제:** 8.0에서 검색 설정 `INDEX`가 `INDEX_PREFIX`로 바뀌었고, 8.1의 검색은 `modelsearch` 패키지 위에서 돈다. 백엔드 경로(`wagtail.search.backends.database`)가 그대로인지 모른다(추측). 결과 목록 · 순서 · 종류 표시(빵만 쌍점 없음 ⚠)가 원본과 같아야 한다.
- **근거:** gap.md K5 · T6 — `bakerydemo/settings/base.py:179-184` · `bakerydemo/search/views.py:26-36` · `templates/search/search_results.html`, [문서-8.0], [해석-목표](`modelsearch==1.3.2`)
- **완료 상태:** `bread` 검색 결과가 원본과 같은 6개 · 같은 순서이고, 「Bread Anpan」 · 「Location: Reykjavik」이 그대로다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_search` → S1 통과
  - 브라우저 `/search/?q=bread` → 「Bread Bagel, Bread Black bread, Blog post: Bread and Circuses, …」 6개

### PR8 본문(StreamField) JSON 변환 · 데이터 마이그레이션
- **문제:** 본문 칸(블로그 · 빵 · 매장 · 홈 · 소개 · 문의의 `body`)의 저장 형식이 텍스트에서 JSON으로 바뀐다. 새 마이그레이션이 실제 DB를 변환한다. `taggit` · `modelcluster` · `treebeard`도 각자 마이그레이션을 낸다. 본문 글자나 페이지 · 그림 · 태그 · 문의 수가 달라지면 안 된다.
- **근거:** gap.md D1 · D3 · T2 — `base/models.py:124,174,306,350` · `blog/models.py:70` · `breads/models.py:101` · `locations/models.py:142`, [문서-3.0] · [문서-6.0], 실측 D1(페이지 31 · 그림 37 · 모음 4 · 태그 13 · 문의 1)
- **완료 상태:** 빠진 마이그레이션이 없고, 테스트 DB와 실제 DB 모두 올리기 전과 수가 같으며, 블로그 본문 첫 문장이 같다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py makemigrations --check --dry-run` → `No changes detected`
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_data TEST.test_blog` → D1 · B4 통과
  - 4부 실제 DB: `Copy-Item bakerydemodb ..\bakerydemodb.before` 뒤 올리고, 페이지 · 그림 수를 올리기 전과 비교(D2)
  - 브라우저 `/blog/wild-yeast/` → 본문이 「Yeasts are eukaryotic, …」로 시작

### PR9 블로그 태그 화면 (`@route`)
- **문제:** 태그 화면은 `RoutablePageMixin`의 `@route`로 만든다. 4.0부터 `re_path`로 넘겨 그대로 동작한다고 하지만 정규식 `^tags/([\w-]+)/$`, 없는 태그의 돌려보내기 · 안내, 끝 `/` 없는 태그 링크의 301(⚠)이 같은지는 돌려 봐야 안다.
- **근거:** gap.md K6 — `bakerydemo/blog/models.py:12,117-122,181-198`, [문서-4.0]
- **완료 상태:** 태그 yeast → 글 3개(트리 순서), pie → 「Oh, snap…」, nope → `/blog/`로 302와 안내, `/blog/tags/yeast` → 301이 원본과 같다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_blog` → B2 · B3 통과
  - 브라우저 `/blog/` 에서 태그 「yeast」 누르기 → 「Viewing all blog posts by yeast」와 글 3개

### PR10 문의 폼 (`AbstractEmailForm`)
- **문제:** 폼 빌더와 메일 보내기는 판마다 바뀌었다(3.0부터 보내는 · 받는 주소 검사 등). 칸 5개 · 감사 화면 · 저장 · 메일 · 잘못된 입력 거절이 원본과 같아야 한다(추측 — 바뀐 곳은 못 찾음).
- **근거:** gap.md K7 — `bakerydemo/base/models.py:18,330-360` · `templates/base/form_page.html` · `templates/base/form_page_landing.html`, [문서-3.0]
- **완료 상태:** 다 채워 보내면 「Thanks! We've received your message …」, 저장 수 +1, `us@example.com` 앞으로 메일 1통. 빈 칸이나 틀린 메일이면 저장되지 않는다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_contact` → C1 · C2 통과
  - 브라우저 `/contact-us/` 에서 보내기 → 감사 화면 (서버 창에 메일 내용이 찍힌다)

### PR11 페이지 트리 · 그림 순서 · 렌디션
- **문제:** 메뉴 · 빵 부스러기 · 홈 소개 칸은 트리 순서와 `.specific()`에, 갤러리는 정렬 없는 그림 조회에 기댄다. 새 판에서 순서가 달라질 수 있다(추측). 그림 렌디션은 Willow 1.12 · Pillow 13으로 새로 만들어진다.
- **근거:** gap.md T1 · T3 · T4 · D4 — `bakerydemo/base/templatetags/navigation_tags.py:20-91` · `base/templatetags/gallery_tags.py:11` · `templates/base/home_page.html` · 이미지 태그 20곳
- **완료 상태:** 메뉴 6개 순서, 빵 부스러기, 홈 세 칸의 목록, 갤러리 그림 11개의 제목 순서가 원본과 같고, 그림이 모두 열린다(200).
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_menu TEST.test_home TEST.test_gallery` → M1 · M3 · H2 · G1 통과
  - 브라우저 `/` · `/gallery/` → 그림이 깨지지 않고 보인다

### PR12 외부 연동 API 응답
- **문제:** 8.1에서 API v2는 「no changes」지만, 2.16 → 8.0 사이에 응답 키나 `total_count`(4.0의 다중 사이트 거르기)가 바뀌었는지 모른다(추측). 항목 이름과 값, limit 20 상한(⚠), `fields` 거부(⚠)가 같아야 한다.
- **근거:** gap.md §3 「외부 연동 API」 · P2 — `bakerydemo/api.py`, [문서-8.1], 실측 A1–A3
- **완료 상태:** `/api/v2/pages/`의 키 · `total_count` 30 · 첫 항목 값, `?limit=50` → 400, `/api/v2/pages/62/`의 `meta`가 `TEST/expected/`와 같다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_api` → A1 · A2 · A3 통과
  - 브라우저 `/api/v2/pages/` → `"total_count": 30`

### PR13 날짜 · 시각 표기
- **문제:** Django 5.0에서 `USE_L10N` 설정이 없어졌다. 지금 값이 `True`라 같을 것으로 보지만(추측), 「Jan. 12, 2019」 · 「9 a.m. - 6 p.m.」 · 「noon」 표기가 바뀌면 블로그 · 매장 화면이 달라진다.
- **근거:** gap.md K9 — `bakerydemo/settings/base.py:152`, [문서-8.1] 「removes the obsolete USE_L10N usage」
- **완료 상태:** 블로그 날짜와 매장 영업시간 표기가 원본과 같다.
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py test TEST.test_blog TEST.test_locations` → B1 · B4 · L2 통과
  - 브라우저 `/locations/london/` → 「SUN : 9 a.m. - noon」

---

## 올리지 않은 줄

| gap.md # | 줄 | 올리지 않은 이유 |
|---|---|---|
| P6 | `django-dotenv==1.4.1` | 목표 판과 함께 해석되고 순수 파이썬이다. 막지도 기능을 깨지도 않는다 |
| P7 | 배포용 `requirements/production.txt`(2019년 판) | 로컬 유저 기능에 쓰이지 않는다. **정함: 이번에 올리지 않는다**(`notes/decisions.md` P7 · K11) |
| K8 | `DEFAULT_AUTO_FIELD` | 설정에 `AutoField`로 박혀 있어 Django 6의 기본값 변경이 id 칸에 닿지 않는다 |
| K10 | 매장 `is_open` (화·목 닫힘 ⚠) | 프레임워크와 무관한 코드라 올리기로 바뀌지 않는다. 원본 버그는 L3 테스트로 그대로 지킨다 |
| K11 | 배포 설정 `STATICFILES_STORAGE` · `DEFAULT_FILE_STORAGE` | dev · 테스트가 쓰지 않는다. P7과 함께 이번에 올리지 않는다 |
| K12 | `BASE_URL` → `WAGTAILADMIN_BASE_URL` | 관리 알림 메일 설정 — 챌린지 범위 밖(관리 화면) |
| T5 | 문의 폼 렌더링 | 칸을 하나씩 그려서 Django 5의 기본 렌더러 변경이 닿지 않는다. 폼 동작 위험은 PR10에서 본다 |
| F1 | jQuery 1.12.4 · bootstrap.js 3.3.7 교체 | 정적 파일이라 올리기를 막지 않고 지금 기능도 깨지 않는다. 교체하면 오히려 ☰ 메뉴(M2) 동작이 바뀐다. **정함: 이번에 바꾸지 않는다** — 판 올리기 뒤 다음 작업(`notes/decisions.md` F1) |
