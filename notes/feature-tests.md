# 기능 고정 기록 — 4부 (2026-12-09)

**결론:** 원본(`.venv`, Wagtail 2.16.3 · Django 4.0.10)에서 기능 중심 테스트 **42개가 모두 통과**하고, 일부러 넣은 버그 **35개를 모두 잡았다**(처음 34/35 → M3 보강 뒤 35/35).

## 만든 것

| 파일 | 내용 |
|---|---|
| `TEST/support.py` | 예제 데이터 적재(`load_initial_data`, 임시 `MEDIA_ROOT`) · 화면 글자 · 링크 뽑기 · 기대값 비교(`CAPTURE_EXPECTED=1`이면 Wagtail 2.16에서만 한 번 기록) · 검색 기록 조회(옮겨진 모델도 읽음) · 시각 고정 |
| `TEST/test_menu.py` 외 9개 | 체크리스트 M · H · B · R · L · S · C · G · A · D — 테스트 42개 |
| `TEST/expected/*.json` | 원본 실측 기대값 42개 |

## 원본에서 돌린 결과

```
.\.venv\Scripts\python.exe -W ignore manage.py test TEST
Found 42 test(s).
Ran 42 tests in 13.676s
OK
```

- 기록한 기대값을 `TEST/checklist.md`의 `[실측]` 값과 대조했다 — 모두 같다. 남았던 `[정적]` 줄 가운데 R2 · R3 · S3을 이번에 실측했다(남은 것은 D2 하나).
- 모델은 `apps.get_model('<앱>.<모델>')`로 부른다 — `wagtail.core` → `wagtail` 경로 변경과 무관하게 같은 테스트가 새 판에서 돈다.
- 테스트는 `DEBUG=False`로 돌아 서버가 그림을 내주지 않으므로, G1은 「그림 주소가 가리키는 파일이 있다」로 확인한다.

## 일부러 깨 보기

방법: 저장소 밖(scratchpad)에 앱 사본을 만들어 버그를 하나씩 넣고 그 화면의 테스트 모듈을 돌린 뒤 되돌린다. 저장소의 앱 파일은 건드리지 않았다(`git status` — 앱 변경 없음).

| 번호 | 넣은 버그 | 파일 | 결과 |
|---|---|---|---|
| M1 | 메뉴 글자를 slug로 | `templates/tags/top_menu.html` | FAIL(잡음) |
| M1 | 현재 위치 표시 끔 | `base/templatetags/navigation_tags.py` | FAIL |
| M2 | ☰ 단추가 다른 영역을 가리킴 | `templates/includes/header.html` | FAIL |
| M3 | 빵 부스러기 깊이 조건 한 칸(`<= 2` → `<= 3`) | `base/templatetags/navigation_tags.py` | 처음 **PASS(놓침)** → 섹션 화면 테스트(`test_m3_breadcrumbs_on_section_pages`)를 더한 뒤 FAIL |
| M4 | 404 문구 · 푸터 글 비움 · 검색 폼 주소에 `/` | `templates/404.html` · `navigation_tags.py` · `header.html` | FAIL ×3 |
| H1 | 소개 글 빠짐 | `templates/base/home_page.html` | FAIL |
| H2 | Breads 칸 4 → 3개 | `templates/base/home_page.html` | FAIL |
| B1 | 블로그 순서 뒤집힘 | `blog/models.py` | FAIL |
| B2 | 태그로 거르지 않음 · 없는 태그 안내 빠짐 | `blog/models.py` | FAIL ×2 |
| B3 | 태그 정렬 · 중복 제거 안 함 | `blog/models.py` | FAIL |
| B4 | 글 날짜 빠짐 | `templates/blog/blog_page.html` | FAIL |
| R1 | 빵 순서 뒤집힘 · 목록에서 원산지 빠짐 | `breads/models.py` · `breads_index_page.html` | FAIL ×2 |
| R2 | 재료 칸 안 보임 | `templates/breads/bread_page.html` | FAIL |
| R3 | 한 쪽 12 → 13개 | `breads/models.py` | FAIL |
| L1 | 매장 이름 역순 | `locations/models.py` | FAIL |
| L2 | 쉬는 날 문구 | `templates/locations/location_page.html` | FAIL |
| L3 | 닫는 시각 경계 한 칸 · 요일 버그를 고침(⚠원본 동작 변경) | `locations/models.py` | FAIL ×2 |
| S1 | 매장 종류 쌍점 빠짐 · 빵 종류에 쌍점(⚠원본 동작 변경) | `templates/search/search_results.html` | FAIL ×2 |
| S2 | 결과 없음 문구 | `templates/search/search_results.html` | FAIL |
| S3 | 검색 기록 안 남김 · 한 쪽 10 → 11개 | `search/views.py` | FAIL ×2 |
| C1 | 감사 글 빠짐 · 폼 칸 이름표 빠짐 | `form_page_landing.html` · `form_page.html` | FAIL ×2 |
| C2 | 잘못된 입력이어도 감사 화면 | `templates/base/form_page.html` | FAIL |
| G1 | 모든 모음의 그림 | `base/templatetags/gallery_tags.py` | FAIL |
| G2 | 소개 본문 빠짐 | `templates/base/standard_page.html` | FAIL |
| A1 · A2 | `pages` 끝점 이름 바뀜 | `api.py` | FAIL(6개 모두) |
| A3 | `images` 끝점 이름 바뀜 | `api.py` | FAIL |
| D1 | 자동 생성 페이지를 안 지움 | `base/management/commands/load_initial_data.py` | FAIL |

- **원본 버그가 고쳐지는 것도 잡는다**: 화 · 목 영업 상태(L3)와 「Bread」 쌍점(S1)을 고친 버그는 테스트가 실패한다 — 새 판에서 원본 동작이 바뀌면 알 수 있다.
- **놓친 줄과 보강**: M3 한 줄 — 경계(홈 바로 아래 섹션 화면)를 보지 않았다. 기준점 태그 전이라 테스트를 더했다(`notes/decisions.md`).
- **잡지 못하는 곳(테스트 밖)**: ☰ 메뉴가 실제로 열리고 닫히는 JS 동작(M2 `[수동]`), 관리 화면, 배포 설정.

## 다음

1. 사람: 테스트 기준점 커밋 · 태그 `tests-baseline` (권한 deny로 Claude는 못 한다)
2. `TEST/` 잠금(H1 · H2) — `.claude/settings.json` deny
3. 4부 올리기(`fix-issue`)
