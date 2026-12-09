# 차이 분석 — 2022 원본 → Wagtail 8.1 · Django 6 · Python 3.12

**결론:** 셋 가운데 하나만 먼저 올릴 수 없다. Django 6.0은 Python 3.12 이상만 받고(①), Wagtail 8.1은 Django 5.2 이상과 Python 3.11 이상만 받으며(②), 지금 Wagtail 2.16은 Pillow를 10 아래로 묶는다(③). 그래서 판 셋을 **한 번에** 올려야 한다. 막는 것은 패키지 판 범위와, 2.16 → 8.1 사이에 없어진 API를 쓰는 코드다. 템플릿과 데이터에는 깨질 위험이 있고, 프런트(jQuery · bootstrap.js)는 올리기를 막지 않는다.

- 이번에는 고치지도 설치하지도 않았다. 판 범위는 실제 해석 시험(`uv pip compile`, 설치 없음)으로 확인했다.
- 근거 기호 — `파일:줄`(저장소, 태그 `legacy-start`) · `[해석]`(아래 명령 출력) · `[문서]`(Wagtail 공식 문서) · `[실측]`(원본 실행, `notes/keep.md`) · **추측**(직접 확인하지 못함)
- 영향 기능 번호는 `TEST/checklist.md`의 번호다(M 메뉴 · H 홈 · B 블로그 · R 빵 · L 매장 · S 검색 · C 문의 · G 갤러리 · A API · D 데이터).

## 0. 근거로 쓴 출력과 문서

| 기호 | 무엇 | 출력 요지 |
|---|---|---|
| [해석-목표] | `kituv.py pip compile` — `Django>=6.0,<6.1` · `wagtail>=8.1,<8.2` · `wagtailfontawesome` · `django-debug-toolbar` · `django-dotenv==1.4.1`, `--python-version 3.12` | 해석됨: django 6.0.11 · wagtail 8.1 · pillow 13.0.0 · willow 1.12.0 · django-debug-toolbar 8.0.0 · wagtailfontawesome 1.2.1 · django-taggit 6.1.0 · django-modelcluster 6.5.1 · django-treebeard 5.3.1 · djangorestframework 3.18.3 · modelsearch 1.3.2 · django-tasks 0.12.0 |
| [해석-범위유지] | 위와 같되 `requirements/base.txt`의 범위 그대로(`wagtailfontawesome>=1.1.3,<1.2` · `django-debug-toolbar>=3.2,<4`) | 해석됨: wagtailfontawesome 1.1.4 · django-debug-toolbar 3.8.1 — 메타데이터상 막히지 않을 뿐, Django 6에서 돌아가는지는 **추측** |
| [해석-3.10] | [해석-목표]를 `--python-version 3.10`으로 | 실패: 「django>=6.0,<=6.0.11 only supports >=3.12」 |
| [해석-사슬] | `Django>=4.0,<4.1` · `wagtail>=2.16,<2.17` · `pillow>=10` | 실패: 「wagtail>=2.16,<=2.16.3 depends on pillow>=4.0.0,<10.0.0」 |
| [문서-표] | docs.wagtail.org 「Upgrading Wagtail」 지원 표 | 2.16: Django 3.2 · 4.0 / Python 3.7–3.10 · 5.2 LTS: Python 3.12 첫 지원 · 5.0: Django 4.0 지원 끝 · 7.2: Django 6.0 첫 지원 · **8.1: Django 5.2 · 6.0 · 6.1 / Python 3.11–3.15**, LTS 아님 |
| [문서-3.0] | 3.0 릴리스 노트 | `wagtail.core` → `wagtail`, `wagtail updatemodulepaths` 추가, `wagtail.admin.edit_handlers` → `wagtail.admin.panels`, `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel` → `FieldPanel`, StreamField에 `use_json_field=True` 요구 |
| [문서-6.0] | 6.0 릴리스 노트 | `wagtail.contrib.modeladmin` 제거(외부 `wagtail-modeladmin`), `Query` 모델이 `wagtail.contrib.search_promotions`로 옮겨짐, `use_json_field` 불필요 |
| [문서-8.0] | 8.0 릴리스 노트 | 검색 설정 `INDEX` → `INDEX_PREFIX`, `TAG_LIMIT` 등 이름 변경 |
| [문서-8.1] | 8.1 릴리스 노트 | Python 3.10 지원 끝, API v2는 「no changes」(8.2부터 지원 중단 경고, 9.0 제거 예정) |
| [문서-4.0] | 4.0 릴리스 노트 | `RoutablePageMixin`의 `@route`는 그대로 동작(`re_path`로 넘김), 제거 계획 없음 |

## 1. 판 사다리 — 무엇이 무엇을 막나

| 구성 | 지금 | 목표 | 막는 사슬 | 근거 |
|---|---|---|---|---|
| Python | 3.10.22 | 3.12 | Django 6.0이 3.12 이상만 받는다 · Wagtail 8.1이 3.10을 버렸다 | [해석-3.10] · [문서-8.1] |
| Django | 4.0.10 | 6.0 | Wagtail 2.16이 Django 3.2 · 4.0만 받는다 · Wagtail 8.1은 Django 5.2 이상만 받는다 | `requirements/base.txt:1` `Django>=4.0,<4.1` · [문서-표] |
| Wagtail | 2.16.3 | 8.1 | 2.16이 Pillow를 10 아래로 묶는다 → 3.12용 새 Pillow를 못 쓴다 | `requirements/base.txt:3` `wagtail>=2.16,<2.17` · [해석-사슬] |
| Pillow | 9.5.0 | 13.0.0 | Wagtail 2.16의 `pillow<10` · 교안: Pillow 9.5에는 Python 3.12용 설치 파일이 없다(**추측** — 해석 시험은 파일 존재까지 보지 않는다) | `setup/lock-2022.txt` `pillow==9.5.0` · [해석-사슬] |

→ 나눠 올린다면 디딤돌은 LTS 판이다: 2.16 → 4.1 LTS → 5.2 LTS(여기서 Python 3.12) → 6.3 LTS → 7.0 LTS → 7.4 LTS(Django 6.0) → 8.1 [문서-표]. 교안의 계획은 **한 번에** 올리고, 막히면 이 사다리로 돌아간다.

## 2. 차이 표 — 패키지 · 코드 · 템플릿 · 프런트 · 데이터

「구분」 — **막음** = 이것을 풀지 않으면 목표 판에서 서버 · 테스트가 뜨지 않는다. **위험** = 뜨지만 유저 결과가 달라질 수 있다. **낮음** = 근거를 보니 영향이 작다.

| # | 영역 | 구분 | 무엇이 달라지나 | 근거 | 영향 기능 |
|---|---|---|---|---|---|
| P1 | 패키지 | 막음 | `Django>=4.0,<4.1` → `>=6.0,<6.1` | `requirements/base.txt:1` · [해석-목표] | 전부 |
| P2 | 패키지 | 막음 | `wagtail>=2.16,<2.17` → `>=8.1,<8.2` (Pillow 13 · Willow 1.12 · taggit 6 · modelcluster 6 · treebeard 5 · DRF 3.18이 따라 올라감) | `requirements/base.txt:3` · [해석-목표] | 전부 |
| P3 | 패키지 | 막음 | Python 3.10 → 3.12: 새 가상환경(`.venv312`)이 필요하다. `runtime.txt`는 `python-3.10.2` | `runtime.txt:1` · [해석-3.10] | 전부 |
| P4 | 패키지 | 위험 | `wagtailfontawesome>=1.1.3,<1.2`: 범위 그대로면 1.1.4. 1.1.4는 `pkg_resources`를 쓴다 — 원본은 이 때문에 `setuptools==81.0.0`을 고정했고, 새 가상환경에 setuptools가 없거나 새것이면 import가 실패할 수 있다(**추측**). 범위를 풀면 1.2.1 | `.venv\…\wagtailfontawesome\wagtail_hooks.py:2` `from pkg_resources import parse_version`(셋업 data 단계 경고) · `setup/lock-2022.txt` 2줄 주석 · [해석-범위유지] · [해석-목표] | M4 푸터 아이콘 · M3 홈 아이콘(`templates/includes/head.html:30-31` `{% fontawesome_css %}`) |
| P5 | 패키지 | 위험 | `django-debug-toolbar>=3.2,<4` → 3.8.1은 Django 6을 지원하지 않을 수 있다(**추측**). 범위를 풀면 8.0.0. 툴바는 모든 설정에서 켜진다 | `requirements/base.txt:5` · `bakerydemo/settings/base.py:66,78` · `bakerydemo/urls.py:5,24` · [해석-범위유지] | 전부(미들웨어 · URL이 깨지면 모든 화면) |
| P6 | 패키지 | 낮음 | `django-dotenv==1.4.1`: 목표와 함께 해석된다. 순수 파이썬 | `requirements/base.txt:2` · `bakerydemo/wsgi.py:12,16` · [해석-목표] | 없음(서버 시작) |
| P7 | 패키지 | 범위 판단 | `requirements.txt` → `requirements/production.txt`: elasticsearch 5.5.3 · psycopg2<3 · whitenoise 5.0 · django-storages 1.8 · boto3 1.9 등 2019년 판이 Django 6과 맞지 않을 수 있다(**추측**). 배포용이라 로컬 기능에는 안 쓴다 | `requirements.txt:1` · `requirements/production.txt` | 없음(로컬) — 올릴지 사람이 정한다 |
| K1 | 코드 | 막음 | `wagtail.core` 모듈 경로 → `wagtail`. 앱 모델 · 태그 · 검색 · URL · 관리 명령과 **옛 마이그레이션**까지 쓴다(`wagtail updatemodulepaths`로 기계적으로 바꿈) | `bakerydemo/settings/base.py:60` `'wagtail.core'` · `urls.py:9` · `base/models.py:16-17` · `blog/models.py:14-15` · `breads/models.py:10-11` · `locations/models.py:9,11` · `search/views.py:5` · `base/blocks.py:3` · `base/templatetags/navigation_tags.py:3` · `base/management/commands/load_initial_data.py:8` · `*/migrations/0001_initial.py` 등 · [문서-3.0] | 전부 |
| K2 | 코드 | 막음 | `wagtail.admin.edit_handlers` → `wagtail.admin.panels`, `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel` → `FieldPanel`. 모델 파일을 import하는 순간 실패하므로 관리 화면 밖의 유저 화면도 막는다 | `base/models.py:8-14,19` · `blog/models.py:13,16,18,38` · `breads/models.py:7-8,14` · `locations/models.py:10,13` · [문서-3.0] | 전부 |
| K3 | 코드 | 막음 | `wagtail.contrib.modeladmin` 제거(6.0). 앱 시작 때 `wagtail_hooks.py`가 읽히므로 관리 화면 밖도 막는다. 바꿀 길: 스니펫 뷰셋으로 옮기기 또는 외부 `wagtail-modeladmin` 패키지 | `bakerydemo/base/wagtail_hooks.py:1-2,71-72` · `settings/base.py:57` · [문서-6.0] | 전부(시작) · 관리 화면 메뉴 |
| K4 | 코드 | 막음 | 검색 기록 `wagtail.search.models.Query` → `wagtail.contrib.search_promotions.models.Query`(6.0). `search_promotions`는 이미 `INSTALLED_APPS`에 있다 | `bakerydemo/search/views.py:6,38-41` · `settings/base.py:44` · [문서-6.0] | S1 · S2 · S3 |
| K5 | 코드 | 위험 | 검색 설정 `'INDEX'` → `'INDEX_PREFIX'`(8.0). 검색 백엔드는 이제 `modelsearch` 패키지 위에 있다(해석 목록에 `modelsearch` — 경로 `wagtail.search.backends.database`가 그대로인지 **추측**) | `bakerydemo/settings/base.py:179-184` · [문서-8.0] · [해석-목표] | S1 (결과 · 순서) |
| K6 | 코드 | 위험 | 블로그 태그 화면 `RoutablePageMixin` · `@route`: 4.0부터 `re_path`로 넘기며 그대로 동작한다고 한다. 정규식 `^tags/([\w-]+)/$`의 동작은 실측으로 확인해야 한다 | `bakerydemo/blog/models.py:12,181-198` · [문서-4.0] | B2 · B3 |
| K7 | 코드 | 위험 | 문의 폼 `AbstractEmailForm`: 3.0부터 보내는 · 받는 주소를 검사한다. 메일 보내기 · 저장 · 감사 화면 동작은 판마다 바뀌었을 수 있다(**추측**) | `bakerydemo/base/models.py:18,330-360` · [문서-3.0] | C1 · C2 |
| K8 | 코드 | 낮음 | `DEFAULT_AUTO_FIELD`: Django 6.0에서 기본값이 `BigAutoField`로 바뀌었지만 설정이 `AutoField`로 박혀 있어 id 칸이 바뀌지 않는다 | `bakerydemo/settings/base.py:91` | D1 · D2 |
| K9 | 코드 | 낮음 | `USE_L10N`: Django 5.0에서 설정이 없어졌다. 지금 값이 `True`라 날짜 · 시각 표기(「Jan. 12, 2019」 「9 a.m.」)는 같을 것이다(**추측**) | `bakerydemo/settings/base.py:152` · [문서-8.1] 「removes the obsolete USE_L10N usage」 | B1 · B4 · L2 |
| K10 | 코드 | 낮음 | 영업 상태 `is_open`: 타임존 없는 `datetime.now()`와 요일 비교 버그(화·목 닫힘)는 프레임워크와 무관하게 그대로다. `USE_TZ = True`도 설정에 박혀 있다 | `bakerydemo/locations/models.py:185-197` · `settings/base.py:154` · [실측] L3 | L3 (⚠원본 동작 유지) |
| K11 | 코드 | 낮음 | 배포 설정 `STATICFILES_STORAGE` · `DEFAULT_FILE_STORAGE`는 Django 5.1에서 없어졌다(`STORAGES`로). dev · 테스트는 안 쓴다 | `bakerydemo/settings/production.py:92,101,110` | 없음(로컬) — P7과 함께 판단 |
| K12 | 코드 | 낮음 | `BASE_URL` → `WAGTAILADMIN_BASE_URL`(관리 알림 메일). 유저 화면 밖 | `bakerydemo/settings/dev.py:8` · `production.py:34` | 없음 |
| T1 | 템플릿 | 위험 | 이미지 태그 `{% image … fill-… %}` 20곳: Willow 1.4 → 1.12, Pillow 9 → 13로 렌디션을 새로 만든다. 파일 이름 · 크기 · 화질은 바뀔 수 있다(테스트는 「열리면 200」만 본다) | `templates/base/home_page.html:7,31,49,87,112` · `templates/blog/blog_index_page.html:30` · `templates/tags/gallery.html:4` 등 | H2 · B1 · R1 · L1 · G1 |
| T2 | 템플릿 | 위험 | StreamField 본문 `{{ page.body }}`: 저장 형식이 JSON으로 바뀐다(D1). 블록 HTML 템플릿은 그대로라도 출력 글자를 실측과 맞춰야 한다 | `templates/blog/blog_page.html` · `templates/base/home_page.html` 「page.body」 · `bakerydemo/base/blocks.py` | B4 · H1 · L2 · G2 |
| T3 | 템플릿 | 위험 | 메뉴 · 빵 부스러기 · 홈 소개 칸은 `get_children().live().in_menu()` · `.specific()` · `ancestor_of`로 만든다. 트리 순서 · `specific` 동작이 같아야 한다(**추측** — 바뀐 근거는 못 찾음) | `bakerydemo/base/templatetags/navigation_tags.py:20-91` · `templates/base/home_page.html` `slice` · `breads/models.py:189-190` | M1 · M3 · H2 |
| T4 | 템플릿 | 위험 | 갤러리 그림 순서: `Image.objects.filter(collection=…)`에 `order_by`가 없다. 새 판의 `Image` 기본 정렬에 따라 순서가 바뀔 수 있다(**추측**) | `bakerydemo/base/templatetags/gallery_tags.py:11` | G1 |
| T5 | 템플릿 | 낮음 | 폼 렌더링: `{{ field.label_tag }}` · `{{ field }}`를 하나씩 그린다. Django 5의 div 기본 렌더러는 `form.as_*`에만 해당한다 | `templates/base/form_page.html` | C1 |
| T6 | 템플릿 | 위험 | 검색 결과 종류 이름을 `result.specific.content_type.model`로 가른다(빵만 쌍점 없음 — ⚠원본 동작). 결과 정렬은 `Page.objects.live().filter(id__in=…)`의 기본 정렬(트리 순서)에 기댄다 | `templates/search/search_results.html` · `bakerydemo/search/views.py:26-36` · [실측] S1 | S1 |
| F1 | 프런트 | 낮음(막지 않음) | jQuery 1.12.4 · bootstrap.js 3.3.7 · html5shiv · respond는 정적 파일이라 Python 판과 무관하게 계속 돈다. 지원이 끝난 JS라 교체는 별도 판단 — 바꾸면 ☰ 메뉴 동작이 바뀐다 | `bakerydemo/static/js/` 4개 · `templates/base.html` 끝 · `templates/includes/head.html:43-47` · `templates/includes/header.html:7` | M2 [수동] |
| F2 | 프런트 | 위험 | FontAwesome 글꼴 아이콘(푸터 GitHub · Twitter · 링크, 빵 부스러기 집)은 `wagtailfontawesome`의 CSS에 기댄다 → P4 | `templates/includes/head.html:30-31` · `templates/includes/footer.html` · `templates/tags/breadcrumbs.html` `fa fa-home` | M3 · M4 |
| D1 | 데이터 | 위험 | StreamField 칸(`body` 4곳 + 폼 `body`)의 저장 형식이 텍스트 → JSON으로 바뀐다(3.0 `use_json_field`, 6.0부터 늘 JSON). 새 마이그레이션이 실제 DB의 본문을 변환한다 | `base/models.py:124,174,306,350` · `blog/models.py:70` · `breads/models.py:101` · `locations/models.py:142` · [문서-3.0] · [문서-6.0] | B4 · H1 · L2 · G2 · D2 |
| D2 | 데이터 | 위험 | 검색 기록(`wagtailsearch.query` 3건 · `querydailyhits` 3건)이 `search_promotions` 표로 옮겨진다. 옮기는 마이그레이션이 데이터를 들고 가는지 **추측** — 실제 DB를 올릴 때 지워질 수 있는 데이터 후보 | `bakerydemo/base/fixtures/bakerydemo.json`(query 3 · querydailyhits 3) · [문서-6.0] | S3 · D2 |
| D3 | 데이터 | 위험 | `wagtailcore`, `taggit` 6, `modelcluster` 6, `treebeard` 5 등이 각자 마이그레이션을 낸다. 페이지 31 · 그림 37 · 태그 13 · 문의 1이 그대로여야 한다 | [해석-목표] · [실측] D1 | D1 · D2 |
| D4 | 데이터 | 낮음 | 그림 원본 파일(`media/original_images/`)은 그대로 쓰고, 렌디션은 새로 만든다 → T1 | `bakerydemo/base/management/commands/load_initial_data.py:31` | G1 |

## 3. 지킬 기능마다 위험 (`notes/keep.md` 8줄 기준)

| keep.md 기능 | 위험 | 깨질 수 있는 곳 (위 표 #) | 판단 근거 |
|---|---|---|---|
| 1 메뉴 · ☰ | 중간 | K1 · T3 · F1 · F2 · P4 | 메뉴 태그가 `wagtail.core` 모델을 쓴다. ☰은 프런트를 바꾸지 않으면 그대로다 |
| 2 블로그 · 태그 | 중간 | K1 · K2 · K6 · T2 · D1 | 태그 화면이 `@route`에 기댄다. 태그 링크의 301(⚠)은 URL 규칙에 기댄다 |
| 3 빵 | 낮음 | K1 · K2 · T1 | 원산지 · 종류는 평범한 외래 키라 바뀔 곳이 적다 |
| 4 매장 · 영업 상태 | 낮음 | K9 · K10 | 시각 표기(`USE_L10N`)가 남은 위험이다. 화·목 버그(⚠)는 그대로 남는다 |
| 5 검색 | **높음** | K4 · K5 · T6 · D2 | 검색 기록 모델 이동 · 검색 설정 이름 · 백엔드 패키지 교체가 겹친다. 결과와 순서를 실측과 맞춰야 한다 |
| 6 문의 | 중간 | K2 · K7 · T5 | 폼 빌더 · 메일 보내기가 판마다 바뀌었다 |
| 7 외부 연동 API | 중간 | P2 · K1 | 8.1에서는 v2 「no changes」[문서-8.1]. 다만 2.16 → 8.0 사이의 응답 키 · `total_count`(4.0 다중 사이트 거르기) 변화는 실측으로 확인해야 한다(**추측**) |
| 8 데이터 | **높음** | D1 · D2 · D3 · K8 | StreamField JSON 변환과 검색 기록 이동이 실제 DB를 바꾼다. 올리기 전에 `..\bakerydemodb.before`로 복사한다 |
| (+) 홈 · 갤러리 | 중간 | T1 · T3 · T4 · F2 | 렌디션 재생성 · 갤러리 정렬 · 아이콘 CSS |

## 4. 추측으로 남은 것 — 직접 확인할 방법

| 추측 | 확인 방법 |
|---|---|
| P4 wagtailfontawesome 1.1.4가 새 가상환경에서 `pkg_resources` 때문에 실패하나 · 1.2.1은 괜찮나 | `.venv312`에 설치한 뒤 `manage.py check` |
| P5 debug-toolbar 3.8.1이 Django 6에서 도나 | 같음 — 실패하면 8.x로 올리거나 dev에서만 켠다 |
| K5 검색 백엔드 경로 · 결과 순서가 같나 | `manage.py test TEST.test_search` (S1 실측값과 비교) |
| K7 문의 메일 · 저장 동작 | `TEST.test_contact` |
| T3 · T4 트리 · 갤러리 순서 | `TEST.test_menu` · `test_home` · `test_gallery` |
| A1–A3 API 응답 키 · 수 | `TEST.test_api` |
| D2 검색 기록이 옮겨지나 | 복사한 DB로 마이그레이션 → `search_promotions` 표의 건수 |
| Pillow 9.5에 Python 3.12용 설치 파일이 없다(교안) | `py -3.12 ..\setup\kituv.py pip install pillow==9.5.0 --only-binary :all: --dry-run --python 3.12` 등 — 필요할 때만 |
| 2.16 → 8.1 사이 `wagtail.core` 호환 경로가 몇 판에서 없어졌나 | 4.x · 5.x 릴리스 노트(이번에 읽지 못함) — 한 번에 올리면 결과는 같다(K1을 모두 바꾼다) |

## 5. 이번에 읽은 것

- 저장소: `requirements/` · `requirements.txt` · `runtime.txt` · `bakerydemo/settings/` · `urls.py` · `api.py` · `wsgi.py` · 앱 `models.py` · `search/views.py` · `base/templatetags/` · `base/wagtail_hooks.py` · `base/blocks.py` · `templates/` · `static/` · 마이그레이션의 import 줄
- 키트: `setup/lock-2022.txt` · 셋업 data 단계 출력
- 공식 문서: docs.wagtail.org 「Upgrading Wagtail」 지원 표, 3.0 · 4.0 · 6.0 · 7.0 · 8.0 · 8.1 릴리스 노트, GitHub wiki 「Release schedule」 (5.x · 7.1–7.4 노트는 읽지 않았다)
- 기록: `notes/request.md` · `notes/keep.md` · `TEST/checklist.md`
