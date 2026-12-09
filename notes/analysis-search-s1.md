# 원인 분석 — S1 `bread` 검색에서 「Bread Bagel」이 빠진다 (2026-12-09)

**결론:** 원본(Wagtail 2.16 SQLite 검색)의 **버그**가 새 판(8.1)에서 저절로 고쳐진 것이다(⚠원본 동작 변경). 앱 코드로 고칠 일이 아니다. 원본을 재현할지, 기대값을 바꿀지는 사람이 정한다 — **추천: 기대값에서 「Bread Bagel」 한 줄을 뺀다(B안).**

## 재현

- `.\.venv312\Scripts\python.exe -W ignore manage.py test TEST` → `Ran 42 tests … FAILED (failures=1)` — `test_s1_results`만 실패
- 새 판에서 같은 데이터로 `BreadPage.objects.live().search('bread')` → `['Black bread']` (원본 기대값: Bagel · Black bread). 블로그 4개는 같다.

## 따라간 근거

| # | 본 것 | 결과 | 근거 |
|---|---|---|---|
| 1 | Bagel의 검색 대상 칸(제목 · 본문 — `breads/models.py:138-140`, `Page.search_fields`) | 「bread」가 어디에도 없다 — 제목 「Bagel」, 본문 `[]`, 소개는 검색 칸이 아니다 | 예제 데이터(`legacy-start` 픽스처) Bagel pk 39 |
| 2 | 원본 색인 표 `wagtailsearch_indexentry`의 Bagel 줄 | 제목 「Bagel」, 본문 빈 칸 — 새 판 색인과 같다 | 실제 DB 백업 `data/bakerydemodb.before`(읽기 전용) |
| 3 | 원본 전문 검색 표 `wagtailsearch_indexentry_fts`에서 `MATCH 'bread'` | 9건 — 그중 **그림** 「Rye Bread」(`image`, object_id **39**) | 같은 DB |
| 4 | Bagel 페이지 id | **39** — 그림 「Rye Bread」의 id와 같다 | 픽스처 |

→ 원본 SQLite 검색은 전문 검색에 걸린 항목을 **종류(content type) 없이 object_id 만으로** 빵 페이지와 맞췄다. 그림 39(「Rye Bread」)가 걸리자 빵 페이지 39(Bagel)가 결과에 섞였다. 새 판(`modelsearch` 위의 DB 백엔드)은 종류까지 맞춘다.
(원본 2.16 백엔드 코드의 해당 줄까지는 열어 보지 않았다 — 「object_id 만으로 맞춘다」는 DB에서 본 결과로 추론한 것이다. **추측**이 섞여 있다.)

## 방법 두 가지

| | A. 원본 동작 재현 | B. 기대값을 새 동작으로 (추천) |
|---|---|---|
| 바꾸는 것 | 검색 뷰에 「같은 id의 그림이 걸리면 그 id의 빵 페이지도 넣는」 코드 | `TEST/expected/S1_results.json`의 `bread` 결과에서 「Bread Bagel」 줄 · 링크 하나를 뺀다 |
| 바꾸는 파일 | `bakerydemo/search/views.py` | `TEST/expected/S1_results.json` (잠금 — 사람만) |
| 고친 뒤 출력 | 원본과 같다 | `bread` → 「Bread Black bread, Blog post: …」 5개 |
| 유저 화면 위험 | 검색과 상관없는 빵이 결과에 계속 섞인다(버그를 일부러 유지). 데이터가 바뀌면 엉뚱한 결과가 늘어난다 | 원본보다 결과가 1개 적다 — 맞는 결과만 남는다 |
| 함께 바뀌는 화면 | 검색 화면 | 없음 |

- A는 「테스트 데이터 값에 맞춘 분기」에 가깝고(`CLAUDE.md` 공통 규칙 4), 유저에게 해로운 동작을 지킨다. B를 추천한다.

## 사람이 할 일 (B를 고르면)

`TEST/`는 잠겨 있어 Claude는 고칠 수 없다. 사람이 `TEST/expected/S1_results.json`의 `"bread"` 항목에서 `Bread Bagel` 글자와 `["Bagel", "/breads/bagel/"]` 링크 한 줄을 지우고, `notes/decisions.md`에 판단을 적은 뒤 커밋한다.
