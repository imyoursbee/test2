# 지킬 기능 체크리스트 — 올린 뒤에도 그대로여야 하는 것

목표: Wagtail 8.1 · Django 6 · Python 3.12 (요청: `notes/request.md`). 범위: 유저 화면 + 외부 연동 API. 관리 화면 제외.

- 한 줄 = 「유저가 하는 일 → 보이는 결과」. 이 목록이 4부의 기능 중심 테스트가 된다(테스트 설계 · 번호 · 데이터셋은 `TEST/checklist.md`).
- 결과 값은 **2022년 원본이 실제로 낸 출력**이다 — 2026-12-09, 원본 가상환경 `.venv`(Wagtail 2.16.3 · Django 4.0.10)와 예제 데이터 DB의 **복사본**에 Django 테스트 클라이언트로 요청해 확인했다(실제 `bakerydemodb`는 바꾸지 않았다).
- `⚠원본 동작` = 원본의 버그나 이상한 동작이다. 고치지 않고 그대로 지킨다. 새 판에서 달라지면 사람이 정한다(`notes/decisions.md`).
- `[수동]` = 브라우저에서 사람이 직접 확인할 줄. `(TEST 번호)` = `TEST/checklist.md`의 줄.

## 요청의 유지할 기능 8줄

### 1. 메뉴: 홈과 위 메뉴로 모든 화면에 간다. 좁은 화면에서는 ☰ 단추로 메뉴가 열린다
- 아무 화면에서 위 메뉴를 본다 → 「Breads, Locations, Blog, Gallery, Contact Us, About」 6개가 이 순서로, 각각 `/breads/` · `/locations/` · `/blog/` · `/gallery/` · `/contact-us/` · `/about/` 로 간다 (M1)
- 블로그 글 화면에서 위 메뉴를 본다 → 「Blog」만 현재 위치로 표시된다 (M1)
- 왼쪽 위 「The Wagtail Bakery」를 누른다 → 홈 `/` 로 간다 (M1)
- [수동] 창 폭을 좁혀 ☰ 단추를 누른다 → 메뉴 6개가 열리고, 다시 누르면 닫힌다 (M2) — 자동으로는 「Mobile menu 단추가 있고 `#main-navigation` 메뉴 영역을 연다」까지만 확인했다

### 2. 블로그: 글 목록의 순서가 그대로이고, 태그를 누르면 그 태그의 글만 남는다
- `/blog/` 를 연다 → 발행일 최신순 「The Great Icelandic Baking Show, Desserts with Benefits, Bread and Circuses, The Joy of (Baking) Soda, The Greatest Thing Since Sliced Bread, Tracking Wild Yeast」 (B1)
- 같은 목록의 글 아래 줄을 본다 → 「March 21, 2019 by Lightnin' Hopkins」, 글쓴이가 둘이면 「Feb. 8, 2019 by Lightnin' Hopkins, Roberta Johnson」 (B1)
- 태그 「yeast」를 누른다 → 「Viewing all blog posts by yeast」와 글 3개 「Tracking Wild Yeast, Bread and Circuses, The Joy of (Baking) Soda」 — ⚠원본 동작: 날짜순이 아니라 트리 순서 (B2)
- 태그 「dessert」를 누른다 → 글 1개 「Desserts with Benefits」 (B2)
- 글이 없는 태그 `/blog/tags/pie/` 를 연다 → 「Oh, snap. Looks like we were too busy baking to write any blog posts. Sorry.」 (B2)
- 없는 태그 `/blog/tags/nope/` 를 연다 → `/blog/` 로 돌아가고 「There are no blog posts tagged with "nope"」 안내가 뜬다 (B2)

### 3. 빵: 빵마다 원산지와 종류가 보인다
- `/breads/` 를 연다 → 11개가 첫 발행 최신순, 첫 줄 「Bolani — Origin Afghanistan — Type Flatbread」, 끝 줄 「Anadama — Origin United States (New England) — Type Yeast bread」 (R1)
- 원산지가 두 줄인 「Appam」 → 「Origin India (Kerala) Sri Lanka」 (R1)
- 「Bolani」를 누른다 → 빵 화면에 「Origin Afghanistan」 「Type Flatbread」, 재료가 없어 「Ingredients」 칸은 없다 (R2)

### 4. 매장: 영업시간과 영업 상태 문구가 보인다
- `/locations/` 를 연다 → 이름순 「Akranes, Hof, Höfn, Reykjavik, Selfoss, Vik」와 주소, 「Map」 링크(예: Reykjavik → `https://google.com/maps/?q=64.144018, -21.950953`) — ⚠원본 동작: 「Hof」가 「Höfn」보다 앞 (L1)
- 「Reykjavik」를 연다 → 「MON : 9 a.m. - 6 p.m.」 … 「SAT : 9 a.m. - 1 p.m.」 「SUN : Closed」 — 요일은 코드 그대로(TUES · THUR) (L2)
- 「Vik」를 연다 → 「FRI : Closed」, 「SUN : 9 a.m. - noon」 (L2)
- 월요일 10:00에 「Reykjavik」를 연다 → 「This location is currently open」, 08:59 → 「Sorry, this location is currently closed」, 09:00 · 18:00 → open, 18:01 → closed (L3)
- 일요일 10:00 → Reykjavik closed, Vik open (L3)
- ⚠원본 동작: 화요일 · 목요일에는 영업시간 안이어도 **모든 매장이 closed** — 요일 비교가 `TUE`/`THU` ↔ 저장값 `TUES`/`THUR`로 어긋난다 (L3)

### 5. 검색: 검색하면 맞는 글 · 빵 · 매장이 나온다
- 「bread」를 검색한다 → 「Bread Bagel, Bread Black bread, Blog post: Bread and Circuses, Blog post: The Great Icelandic Baking Show, Blog post: The Joy of (Baking) Soda, Blog post: The Greatest Thing Since Sliced Bread」 6개, 이 순서 (S1)
- 「Anpan」을 검색한다 → 「Bread Anpan」 — ⚠원본 동작: 빵만 「Bread」 뒤에 쌍점이 없다 (S1)
- 주소에만 있는 말 「Laugavegur」를 검색한다 → 「Location: Reykjavik」 (S1)
- 맞는 것이 없는 말을 검색한다 → 「No results found」, 검색어 없이 `/search/` → 「You didn’t search for anything!」 (S2)
- 같은 말을 두 번 검색한다 → 그 검색어의 조회 수가 2 늘어난다 (S3)
- 머리의 검색창으로 검색한다 → `/search?q=…` 가 `/search/?q=…` 로 넘어간다(301) (M4)

### 6. 문의: 문의를 보내면 감사 화면이 뜬다
- `/contact-us/` 를 연다 → 칸 5개 「Subject * · Your Name * · Your Email * · Purpose *(Comment · Question · Feedback) · Body *」 (C1)
- 다 채워 보낸다 → 「Thanks! We've received your message and will get back to you shortly.」, 보낸 문의가 1건 저장되고 `us@example.com` 앞으로 제목 「Contact message from Wagtail Demo site」 메일이 나간다 (C1)
- Body를 비우거나 메일을 `not-an-email`로 보낸다 → 감사 화면이 아니라 폼이 다시 보이고, 저장되지 않는다 (C2)

### 7. 외부 연동 API: /api/v2/pages/ 응답의 항목 이름과 값이 그대로다
- `/api/v2/pages/` → 맨 위 「meta, items」, `meta.total_count` 30, 항목 20개, 항목 키 「id, meta, title」, `meta` 키 「type, detail_url, html_url, slug, first_published_at, locale」 — 첫 항목 `id` 60 「Welcome to the Wagtail Bakery!」, `html_url` `http://127.0.0.1:8000/` (A1)
- `?offset=20` → 나머지 10개 「Blog … About」 (A1)
- ⚠원본 동작: `?limit=50` → 400 「limit cannot be higher than 20」 (A1)
- `?type=blog.BlogPage` → `total_count` 6, `?type=breads.BreadPage` → 11, `?type=no.Such` → 400 「type doesn't exist」 (A2)
- ⚠원본 동작: `?type=blog.BlogPage&fields=date_published` → 400 「unknown fields: date_published」 — 모델에 공개 API 필드(`api_fields`)가 없다 (A2)
- `/api/v2/pages/62/` → 「Tracking Wild Yeast」, `meta.type` 「blog.BlogPage」, `slug` 「wild-yeast」, `parent.id` 61, `html_url` `http://127.0.0.1:8000/blog/wild-yeast/` (A3)
- `/api/v2/images/` → `total_count` 37, `/api/v2/pages/9999/` → 404 「No Page matches the given query.」 (A3)

### 8. 데이터: DB의 페이지와 이미지가 그대로다
- 예제 데이터 → 페이지 31(블로그 글 6 · 빵 11 · 매장 6) · 그림 37 · 모음 4 · 태그 13 · 보낸 문의 1 (D1)
- 실제 DB `bakerydemodb` 를 올린 뒤 → 페이지 · 그림 수가 올리기 전과 같다 (D2 — 올리기 직전에 잰 수와 비교)

## 둘러보며 더한 기능

- 홈을 연다 → 「Welcome to the Wagtail Bakery!」, 소개 글, 「Learn more about Wagtail」 → `/about/`, 홍보 칸 「Our most excellent bread」 (H1)
- 홈의 세 소개 칸을 본다 → Breads 「Anadama, Anpan, Appam, Arepa」(4개까지), Locations 「Hof, Reykjavik, Vik」(3개까지), Blog 6개 「Tracking Wild Yeast … Desserts with Benefits」(트리 순서) (H2)
- 블로그 목록 위 태그 단추를 본다 → 쓰인 태그만 이름순 「baking, dessert, fermentation, fire, grain, sandwich, soda, yeast」 (B3)
- 태그 단추를 누른다 → ⚠원본 동작: 링크가 끝 `/` 없이 `/blog/tags/yeast` 라 `/blog/tags/yeast/` 로 한 번 넘어간다(301) (B3)
- 블로그 글을 연다 → 부제 「The art of cultivating yeast」, 글쓴이 「Roberta Johnson」, 「Jan. 12, 2019」, 본문, 태그 링크 「yeast」 · 「fermentation」 (B4)
- 빵 목록의 쪽 번호를 `?page=abc` · `?page=99` 로 바꾼다 → 첫 쪽이 그대로 보인다 — ⚠원본 동작: 쪽이 하나뿐인데 「previous 1 next」 막대가 보인다 (R3)
- 홈이 아닌 화면 위를 본다 → 빵 부스러기 「Home › Blog › Tracking Wild Yeast」, 홈에는 없다 (M3)
- 없는 주소를 연다 → 404 「Page not found」 「Sorry, this page could not be found.」, 모든 화면 아래 푸터 「Copyright The Wagtail Bakery, 2019. All rights reserved.」 (M4) — 서버(`DEBUG = True`)에서는 Django 디버그 화면이 나오고, 위 화면은 `DEBUG = False`(테스트 · 운영)에서 나온다
- `/gallery/` 를 연다 → 「Bakeries」 모음의 그림 11개와 제목(「Breads 1」 … 「Sandwich Bread」), 그림마다 열린다(200) (G1)
- `/about/` 를 연다 → 「About」, 「Welcome to the Wagtail Demo Site!」로 시작하는 글 (G2)

## 남은 확인

- [수동] ☰ 메뉴 열고 닫기 — 서버를 켜고(`.\.venv\Scripts\python.exe manage.py runserver 8040`) 브라우저 창을 좁혀 직접 본다.
- 위 줄들은 화면 HTML을 테스트 클라이언트로 읽어 확인했다. 교안대로 브라우저에서 한 번 더 눈으로 볼 줄은 내가 고른다.
