# 전후 비교 보고 — 2022 원본 → Wagtail 8.1 · Django 6 · Python 3.12 (2026-12-09)

**결론:** 목표 판으로 올렸고 실제 DB 데이터도 그대로다. 기능 중심 테스트는 **42개 중 41개 통과** — 남은 1개(S1)는 새 판이 원본 검색 버그를 고친 것이라 사람의 판단을 기다린다(`notes/analysis-search-s1.md`). 리뷰(`review-diff`)는 아직 돌리지 않았다.

## 완료 조건

| # | 조건 | 결과 | 근거 (명령 출력) |
|---|---|---|---|
| 1 | 목표 판 | 참 | `.venv312`: `Python 3.12.16` · wagtail `8.1.1` · Django `6.0.11` · pillow `13.0.0`, `pip check` → `No broken requirements found.` |
| 1 | 점검 · 마이그레이션 | 참 | `manage.py check` → `System check identified no issues (0 silenced).` · `makemigrations --check --dry-run` → `No changes detected` |
| 2 | 유저 기능 그대로 | **거의** | `manage.py test TEST` → `Ran 42 tests … FAILED (failures=1)` — `test_s1_results`만 실패(⚠원본 동작 변경, 미결). 테스트 수 42 = 기준점. 지원 중단 경고(`RemovedIn…` · `DeprecationWarning`) 0건 |
| 2 | 화면 · ☰ 메뉴 | 미확인 | 사람이 새 서버(`.\.venv312\Scripts\python.exe manage.py runserver 8040`)로 `notes/keep.md` 화면과 ☰ 메뉴(M2 [수동])를 본다 |
| 3 | API · 데이터 | 참 | A1–A3 · D1 테스트 통과. 실제 DB 14개 표의 수가 올리기 전(`notes/d2-before.json`)과 같다 — 페이지 31 · 그림 37 · 렌디션 15 · 검색 기록 3 · 일별 조회 3 등 |
| 4 | 커밋 | 사람 | 커밋 · 태그 · 푸시는 권한 deny — 사람이 한다 |
| + | 원본 그대로 | 참 | 원본 `.venv` 그대로(Wagtail 2.16.3 · Django 4.0.10), 실제 DB 백업 `data/bakerydemodb.before` |

## 바꾼 것

| 문제 | 파일 | 무엇을 · 왜 |
|---|---|---|
| PR1 | `requirements/base.txt` · `runtime.txt` | Django 6.0 · Wagtail 8.1 · debug-toolbar 8, Python 3.12.16 |
| PR2 | 앱 `.py` 18개(마이그레이션 포함) | `wagtail updatemodulepaths` — `wagtail.core` → `wagtail` |
| PR3 | `base` · `blog` · `breads` · `locations` `models.py` | `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel` → `FieldPanel` |
| PR4 | `base/wagtail_hooks.py` · `base/models.py` · `breads/models.py` · `settings/base.py` | `modeladmin` → `SnippetViewSet` · `SnippetViewSetGroup`(같은 메뉴 묶음), 모델의 `@register_snippet` 제거(이중 등록 방지) |
| PR5 | `search/views.py` · `base/migrations/0008_copy_search_queries.py` · 픽스처 | `Query`를 `search_promotions`에서 import, 한 번에 올릴 때 사라지는 검색 기록을 복사 |
| PR6 | `templates/includes/head.html` · `static/wagtailfontawesome/` · `settings/base.py` | 8.1과 맞지 않는 `wagtailfontawesome`을 빼고 같은 CSS · 글꼴을 같은 주소로 |
| PR7 | `settings/base.py` | 검색 설정 `INDEX` → `INDEX_PREFIX` |
| PR8 | `base/migrations/0007…` · `blog/migrations/0004…` · 픽스처 | 새 판 필드 정의의 마이그레이션, 예제 데이터를 새 스키마로 다시 뽑음 |
| K12 | `settings/dev.py` | `BASE_URL` → `WAGTAILADMIN_BASE_URL`(점검 경고 제거) |

- 고치지 않은 것: `TEST/` 전부(잠금), 배포 의존성 · 설정, 프런트 JS(jQuery · bootstrap.js) — `notes/decisions.md`

## 사람이 판단할 것

1. **S1** — 기대값에서 「Bread Bagel」을 뺄지(추천) — `notes/analysis-search-s1.md`
2. 새 서버로 화면과 ☰ 메뉴를 직접 본다
3. `review-diff`로 다른 눈의 리뷰를 받을지
