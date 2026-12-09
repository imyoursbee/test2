# 지킬 기능 체크리스트 + 커버리지 데이터셋

판을 올린 뒤에도 그대로여야 하는 기능을 **기능 하나에 1~2줄**로 적는다. 줄 하나가 테스트 하나가 된다(규칙은 `TEST/AGENTS.md`).
범위는 유저 화면과 외부 연동 API다. 관리 화면(`/admin/`)은 넣지 않는다. 사람 말로 쓴 같은 목록은 `notes/keep.md`에 있다.

## 읽는 법

- `번호` — 테스트 이름의 앞머리(`test_b2_…`). 접두어는 화면이다(`AGENTS.md` §2).
- `★` — **올리기로 깨지기 쉬운 기능.** 이 기능을 만드는 코드가 2.16 → 8.1 사이에 바뀌거나 없어진 API를 쓴다(근거는 줄 끝 괄호).
- `⚠원본 동작` — 원본의 버그나 이상한 동작이다. **고치지 않고 그대로 지킨다.** 새 판에서 달라지면 멈추고 사람이 정한다.
- `[수동]` — Django 테스트로 볼 수 없어 사람이 브라우저에서 확인하는 줄.
- 데이터셋 `입력 → 원본 출력` — 한 줄이 assert 하나다. 상태 표시:
  - `[실측]` 원본을 실제로 돌려 확인한 값. 테스트는 이 값을 정답으로 쓴다.
  - `[정적]` 코드를 읽어 예상한 값. 예제 데이터에 없는 경우(테스트가 데이터를 더해야 하는 경계)라 아직 못 쟀다. **`feature-tests`가 원본에서 실측해 `TEST/expected/`에 쓴 값을 정답으로 쓴다.**
- 실측 방법(2026-12-09): 원본 `.venv`(Python 3.10.22 · Wagtail 2.16.3 · Django 4.0.10)를 예제 데이터 DB의 **복사본**에 붙여 Django 테스트 클라이언트로 요청했다. 실제 `bakerydemodb`는 바꾸지 않았다.
- 주의: dev 설정은 `DEBUG = True`라 서버에서 없는 주소는 Django 디버그 화면이 나온다. Django 테스트는 `DEBUG = False`로 돌아 원본 `404.html`이 나온다 — M4는 `DEBUG = False`로 잰 값이다.

## 커버리지 요약

| 화면 | 번호 | 줄 수 | ★ | ⚠원본 동작 | [수동] | 남은 [정적] |
|---|---|---|---|---|---|---|
| 메뉴 · 공통 틀 | M1–M4 | 4 | 1 | 1 | 1 | 0 |
| 홈 | H1–H2 | 2 | 1 | 0 | 0 | 0 |
| 블로그 | B1–B4 | 4 | 2 | 2 | 0 | 0 |
| 빵 | R1–R3 | 3 | 1 | 1 | 0 | 0 |
| 매장 | L1–L3 | 3 | 0 | 2 | 0 | 0 |
| 검색 | S1–S3 | 3 | 2 | 2 | 0 | 0 |
| 문의 | C1–C2 | 2 | 1 | 0 | 0 | 0 |
| 갤러리 · 소개 | G1–G2 | 2 | 1 | 0 | 0 | 0 |
| 외부 연동 API | A1–A3 | 3 | 3 | 2 | 0 | 0 |
| 데이터 | D1–D2 | 2 | 2 | 0 | 0 | 1 |
| **합계** | | **28** | **14** | **10** | **1** | **1** |

요청(`notes/request.md`)의 유지할 기능 8줄은 이렇게 덮인다: 메뉴 → M1 · M2, 블로그 → B1 · B2, 빵 → R1 · R2, 매장 → L1 · L2 · L3, 검색 → S1 · S2, 문의 → C1, API → A1–A3, 데이터 → D1 · D2.

---

## M 메뉴 · 공통 틀

- **M1** ★ 모든 화면의 위 메뉴에 6개 항목이 이 순서로 보이고, 누르면 그 화면으로 간다
  (메뉴 태그 `bakerydemo/base/templatetags/navigation_tags.py:40-55` — `wagtail.core` 경로가 3.0에서 `wagtail`로 바뀜)
  - 데이터셋
    - `/` 를 연다 → 메뉴 글자 순서 「Breads, Locations, Blog, Gallery, Contact Us, About」, 링크 `/breads/` · `/locations/` · `/blog/` · `/gallery/` · `/contact-us/` · `/about/` `[실측]`
    - `/blog/wild-yeast/` 를 연다 → 같은 6개 · 같은 순서, 그중 「Blog」만 현재 위치(active)로 표시 `[실측]`
- **M2** [수동] 좁은 화면에서 ☰ 단추를 누르면 메뉴가 열리고, 다시 누르면 닫힌다
  (`templates/includes/header.html:7` → jQuery 1.12.4 + bootstrap.js 3.3.7 `templates/base.html` 끝)
  - 데이터셋
    - 자동(테스트): `/` HTML에 「Mobile menu」 이름의 단추가 있고, 그 단추가 여는 영역(`#main-navigation`) 안에 M1의 6개 링크가 있다 `[실측]`
    - 수동: 창 폭 < 768px → ☰ 클릭 → 6개 항목 보임 → 다시 클릭 → 숨김 (사람이 브라우저에서 본다)
- **M3** 홈이 아닌 화면 위에 빵 부스러기가 보이고, 홈에는 보이지 않는다 (`navigation_tags.py:79-91`)
  - 데이터셋
    - `/blog/wild-yeast/` → 「Home Blog Tracking Wild Yeast」, 「Home」 링크 `/`, 「Blog」 링크 `/blog/`, 마지막 줄은 링크 없음 `[실측]`
    - `/` → 빵 부스러기 없음 `[실측]`
- **M4** 없는 주소는 404 화면이고, 모든 화면 아래에 푸터 글이 보인다 (`templates/404.html` · `navigation_tags.py:94-101`)
  - 데이터셋
    - `/no-such-page/` (`DEBUG = False`) → 상태 404, 「Page not found」 「Sorry, this page could not be found.」 `[실측]`
    - `/` → 푸터에 「Copyright The Wagtail Bakery, 2019. All rights reserved. "If you read a lot you're well read / If you eat a lot you're well bread."」 `[실측]`
    - ⚠원본 동작: 머리의 검색 폼이 `/search`(끝 `/` 없음)로 보낸다 → `/search?q=bread` 는 `/search/?q=bread` 로 301 `[실측]`

## H 홈

- **H1** 홈 첫머리에 제목 · 소개 · 안내 링크가 보인다
  - 데이터셋
    - `/` → 제목 「Welcome to the Wagtail Bakery!」, 소개 「A sample site designed to demonstrate the capabilities of the Wagtail Content Management System.」, 링크 「Learn more about Wagtail」 → `/about/` `[실측]`
    - `/` → 홍보 칸 제목 「Our most excellent bread」 `[실측]`
- **H2** ★ 홈의 세 소개 칸에 각 섹션의 하위 페이지가 정해진 수까지 트리 순서로 보인다
  (`templates/base/home_page.html` `slice:"4"` · `"3"` · `"6"`, `children()` = 트리 순서 — `.specific()` 동작이 판마다 다를 수 있음)
  - 데이터셋
    - 「Breads」 칸 (최대 4) → 「Anadama, Anpan, Appam, Arepa」 (빵 11개 중 앞 4개 — 경계: 5번째 「Bagel」은 없다) `[실측]`
    - 「Locations」 칸 (최대 3) → 「Hof, Reykjavik, Vik」 (6개 중 앞 3개 — 「Selfoss」 없음) `[실측]`
    - 「Blog」 칸 (최대 6) → 「Tracking Wild Yeast, Bread and Circuses, The Great Icelandic Baking Show, The Joy of (Baking) Soda, The Greatest Thing Since Sliced Bread, Desserts with Benefits」 (6개 전부 — 날짜순이 아니라 트리 순서) `[실측]`

## B 블로그

- **B1** 블로그 목록은 발행일 최신순이고, 글마다 날짜 · 글쓴이가 보인다 (`blog/models.py:170-175`)
  - 데이터셋
    - `/blog/` → 제목 순서 「The Great Icelandic Baking Show, Desserts with Benefits, Bread and Circuses, The Joy of (Baking) Soda, The Greatest Thing Since Sliced Bread, Tracking Wild Yeast」 `[실측]`
    - 같은 화면의 글 아래 줄 → 「March 21, 2019 by Lightnin' Hopkins」 / 「Feb. 8, 2019 by Lightnin' Hopkins, Roberta Johnson」 / 「Feb. 2, 2019 by Roberta Johnson, Lightnin' Hopkins」(글쓴이 둘은 등록 순서, 쉼표) `[실측]`
- **B2** ★ 태그를 누르면 그 태그의 글만 남고, 없는 태그는 블로그로 돌아가며 안내가 뜬다
  (`blog/models.py:181-198` RoutablePageMixin `@route` — `wagtail.contrib.routable_page` 경로 변경, `messages` 사용)
  - 데이터셋
    - `/blog/tags/yeast/` → 「Viewing all blog posts by yeast」, 글 3개 「Tracking Wild Yeast, Bread and Circuses, The Joy of (Baking) Soda」 — ⚠원본 동작: 순서를 정하지 않아(`get_posts`에 `order_by` 없음) 날짜순이 아니라 트리 순서로 나온다 `[실측]`
    - `/blog/tags/dessert/` → 글 1개 「Desserts with Benefits」 (경계: 글 1개) `[실측]`
    - `/blog/tags/pie/` (태그는 있으나 쓰인 글 없음) → 상태 200, 「Viewing all blog posts by pie」 「Oh, snap. Looks like we were too busy baking to write any blog posts. Sorry.」 `[실측]`
    - `/blog/tags/nope/` (없는 태그) → `/blog/` 로 302, 따라가면 안내 「There are no blog posts tagged with "nope"」 `[실측]`
- **B3** 블로그 목록 위 태그 단추는 쓰인 태그만 이름순으로 한 번씩 보인다 (`blog/models.py:213-219` · `:117-122`)
  - 데이터셋
    - `/blog/` → 「baking, dessert, fermentation, fire, grain, sandwich, soda, yeast」 (8개 — 안 쓰인 pineapple · bike · economics · europe · pie는 없다) `[실측]`
    - ⚠원본 동작: 태그 링크 끝에 `/`가 없다 — 「yeast」 링크는 `/blog/tags/yeast`, 누르면 `/blog/tags/yeast/` 로 301 `[실측]`
- **B4** ★ 블로그 글 화면에 소개 · 글쓴이 · 날짜 · 본문 · 태그가 보인다 (StreamField `body` — 3.0+에서 JSON 저장 · `use_json_field` 마이그레이션)
  - 데이터셋
    - `/blog/wild-yeast/` → 제목 「Tracking Wild Yeast」, 부제 「The art of cultivating yeast」, 글쓴이 「Roberta Johnson」, 날짜 「Jan. 12, 2019」, 「Tagged with:」 아래 「yeast」(`/blog/tags/yeast`) · 「fermentation」(`/blog/tags/fermentation`) `[실측]`
    - 같은 화면 본문(StreamField)의 첫 문장 → 「Yeasts are eukaryotic, single-celled microorganisms classified as members of the fungus kingdom.」 `[실측]`

## R 빵

- **R1** ★ 빵 목록에 빵마다 원산지와 종류가 보이고, 첫 발행이 최신인 것부터 나온다
  (`breads/models.py:182-216`, `templates/breads/breads_index_page.html`)
  - 데이터셋
    - `/breads/` → 11개 「Bolani, Black bread, Bhakri, Bazin, Bammy, Baguette, Bagel, Arepa, Appam, Anpan, Anadama」, 첫 줄 「Bolani Origin Afghanistan Type Flatbread」, 끝 줄 「Anadama Origin United States (New England) Type Yeast bread」 `[실측]`
    - 원산지가 두 줄인 빵 「Appam」 → 「Origin India (Kerala) Sri Lanka」(줄바꿈은 공백 하나로 보임) `[실측]`
- **R2** 빵 화면에 원산지 · 종류가 보이고, 재료가 없으면 재료 칸이 없다 (`templates/breads/bread_page.html`)
  - 데이터셋
    - `/breads/bolani/` → 「Origin」 「Afghanistan」, 「Type」 「Flatbread」, 「Ingredients」 제목 없음(예제 빵 11개 모두 재료 0개) `[실측]`
    - 테스트에서 Bolani에 재료 2개(「Flour」 「Water」)를 더함 → 「… Type Flatbread Ingredients Flour Water」 (경계: 0개 ↔ 1개 이상) `[실측]`
- **R3** 빵 목록 쪽 넘김: 한 쪽에 12개, 잘못된 쪽 번호는 첫 쪽·끝 쪽으로 간다 (`breads/models.py:195-204`)
  - 데이터셋
    - `/breads/?page=abc` → 1쪽 (11개 그대로, 첫 줄 「Bolani」) `[실측]`
    - `/breads/?page=99` → 마지막 쪽(= 1쪽, 첫 줄 「Bolani」) `[실측]`
    - ⚠원본 동작: 쪽이 1개뿐인데 쪽 넘김 막대 「previous 1 (current) next」가 보인다 — 조건이 쪽 수가 아니라 항목 수(`paginator.count > 1`) `[실측]`
    - 테스트에서 빵 2개를 더해 13개 → 1쪽 12개(「Test bread 2, Test bread 1, Bolani, …, Anpan」) · 쪽 막대 「previous 1 (current) 2 next」, 2쪽 1개(「Anadama」) (경계 12 ↔ 13) `[실측]`

## L 매장

- **L1** 매장 목록은 이름순이고, 매장마다 주소와 지도 링크가 보인다 (`locations/models.py:114-119`)
  - 데이터셋
    - `/locations/` → 「Akranes, Hof, Höfn, Reykjavik, Selfoss, Vik」 — ⚠원본 동작: DB(SQLite) 문자 비교라 「Hof」가 「Höfn」보다 앞이다 `[실측]`
    - 「Reykjavik」 주소 「Laugavegur 36, 101 Reykjavík, Iceland」, 지도 링크 → `https://google.com/maps/?q=64.144018, -21.950953` `[실측]`
- **L2** 매장 화면에 요일별 영업시간이 보이고, 쉬는 날은 「Closed」다 (`templates/locations/location_page.html`)
  - 데이터셋
    - `/locations/reykjavik/` → 「MON : 9 a.m. - 6 p.m.」, 「TUES : 9 a.m. - 8 p.m.」, 「SAT : 9 a.m. - 1 p.m.」, 「SUN : Closed」 — 요일은 코드 그대로(MON · TUES · THUR) `[실측]`
    - `/locations/london/`(Vik) → 「FRI : Closed」, 「SUN : 9 a.m. - noon」(12:00은 noon) `[실측]`
- **L3** 매장 화면 위에 지금 영업 중인지 문구가 보인다 (`locations/models.py:185-197` — 타임존 없는 `datetime.now()`. 프레임워크와 무관해 올리기 위험은 낮다 — `notes/gap.md` K10)
  - 데이터셋 (시각 고정 — 실측은 `bakerydemo.locations.models.datetime`을 바꿔 끼워 고정했다)
    - Reykjavik, 2019-02-11(월) 10:00 → 「This location is currently open」 `[실측]`
    - Reykjavik, 월 09:00 → open / 월 08:59 → 「Sorry, this location is currently closed」 (여는 시각 경계) `[실측]`
    - Reykjavik, 월 18:00 → open / 월 18:01 → closed (닫는 시각 경계 — 양끝 포함) `[실측]`
    - 2019-02-17(일) 10:00 → Reykjavik closed (쉬는 날) / 같은 시각 Vik → open (일 09–12) `[실측]`
    - ⚠원본 동작: 2019-02-12(화) 10:00 · 2019-02-14(목) 10:00 → Reykjavik · Vik 모두 **closed** — 요일 비교가 `TUE`/`THU` ↔ 저장값 `TUES`/`THUR`로 어긋나 화·목은 늘 닫힘 `[실측]`

## S 검색

- **S1** ★ 검색하면 맞는 블로그 글 · 빵 · 매장이 종류 이름과 함께 나온다
  (`search/views.py` — `wagtail.search.models.Query`는 6.0부터 `wagtail.contrib.search_promotions`로 옮겨짐, DB 검색 백엔드 교체)
  - 데이터셋
    - `/search/?q=bread` → 「You searched for “bread”」, 6개 이 순서 「Bread Bagel, Bread Black bread, Blog post: Bread and Circuses, Blog post: The Great Icelandic Baking Show, Blog post: The Joy of (Baking) Soda, Blog post: The Greatest Thing Since Sliced Bread」 `[실측]`
    - `/search/?q=Anpan` → 「Bread Anpan」 — ⚠원본 동작: 빵만 「Bread」 뒤에 쌍점이 없다(블로그는 「Blog post:」, 매장은 「Location:」) `[실측]`
    - `/search/?q=Laugavegur`(주소에만 있는 말) → 「Location: Reykjavik」 `[실측]`
- **S2** 검색어가 없거나 맞는 것이 없으면 안내가 보인다
  - 데이터셋
    - `/search/` → 「You didn’t search for anything!」 `[실측]`
    - `/search/?q=zzqqxx` → 「No results found」 `[실측]`
- **S3** ★ 검색하면 검색어 기록이 하나 늘고, 결과는 한 쪽에 10개다 (`search/views.py:39-42`, `:45-52`)
  - 데이터셋
    - `/search/?q=Anpan` 두 번 → 검색어 「anpan」의 조회 수 +2 (1 → 3) (기록 모델이 옮겨져도 수는 같아야 한다) `[실측]`
    - 예제 데이터로는 결과가 10개를 넘는 검색어가 없다 → 테스트에서 같은 말이 든 빵을 더해 11개 이상 → 1쪽 10개, `&page=2` → 나머지 1개, `&page=99` → 마지막 쪽(1개), `&page=abc` → 1쪽 (⚠원본 동작: 404가 아니다) `[실측]`

## C 문의

- **C1** ★ 문의 폼을 채워 보내면 감사 화면이 뜨고, 보낸 문의가 저장된다
  (`base/models.py:330-360` `AbstractEmailForm` — 폼 빌더 · `send_mail` 인자 변경)
  - 데이터셋
    - `/contact-us/` → 칸 5개 「Subject *, Your Name *, Your Email *, Purpose *, Body *」, Purpose 선택지 「Comment, Question, Feedback」, Body 도움말 「What's on your mind?」 `[실측]`
    - 다섯 칸을 모두 채워 보냄 → 「Thanks!」 「We've received your message and will get back to you shortly.」, 문의 저장 수 1 → 2, 메일 1통(보낸 이 `you@example.com`, 받는 이 `us@example.com`, 제목 「Contact message from Wagtail Demo site」, 본문에 「Subject: … Your Name: … Purpose: … Body: …」) `[실측]`
- **C2** 필수 칸이 비었거나 메일 형식이 틀리면 보내지지 않는다
  - 데이터셋
    - 「Body」만 빈 채로 보냄 → 감사 화면 아님(200, 폼 다시 보임), 저장 수 그대로 `[실측]`
    - 「Your Email」= `not-an-email` → 감사 화면 아님, 저장 수 그대로 `[실측]`

## G 갤러리 · 소개

- **G1** ★ 갤러리에 「Bakeries」 모음의 그림이 제목과 함께 보인다 (`base/templatetags/gallery_tags.py` — 이미지 렌디션 · `Image` 모델)
  - 데이터셋
    - `/gallery/` → 소개 「Some of our best-baked images, from around the world.」, 그림 11개, 제목 순서 「Breads 1, Breads 2, Breads 3, Breads 4, Breads 5, Breads 6, Yeast, Bedouins, Ølandshvedebrød, Soda Bread, Sandwich Bread」(다른 모음의 그림 26개는 없다) `[실측]`
    - 그림마다 `<img>` 주소를 열면 200 (렌디션 파일 이름은 보지 않는다 — 실측은 앞 3개) `[실측]`
- **G2** 소개 화면이 열리고 제목 · 본문이 보인다
  - 데이터셋
    - `/about/` → 「About」, 본문 첫머리 「Welcome to the Wagtail Demo Site!」 (소개 필드 「Things to know about this demo site」는 화면에 나오지 않는다) `[실측]`

## A 외부 연동 API

- **A1** ★ `/api/v2/pages/` 응답의 항목 이름과 값이 그대로다 (`bakerydemo/api.py` — `wagtail.api.v2` 응답 형식 · `html_url`)
  - 데이터셋
    - `/api/v2/pages/` → 맨 위 키 「meta, items」, `meta.total_count` 30, 항목 20개, 항목 키 「id, meta, title」, `meta` 키 「type, detail_url, html_url, slug, first_published_at, locale」 `[실측]`
    - 첫 항목 → `id` 60, `title` 「Welcome to the Wagtail Bakery!」, `meta.type` 「base.HomePage」, `detail_url` `http://127.0.0.1:8000/api/v2/pages/60/`, `html_url` `http://127.0.0.1:8000/`, `slug` 「home」, `first_published_at` 「2019-02-10T16:24:31.388000Z」, `locale` 「en」 `[실측]`
    - 1~20번 제목 순서(트리 순서) → 「Welcome to the Wagtail Bakery!, Breads, Anadama, Anpan, Appam, Arepa, Bagel, Baguette, Bammy, Bazin, Bhakri, Black bread, Bolani, Locations, Hof, Reykjavik, Vik, Selfoss, Höfn, Akranes」 `[실측]`
    - `?offset=20` → 10개 「Blog, Tracking Wild Yeast, Bread and Circuses, The Great Icelandic Baking Show, The Joy of (Baking) Soda, The Greatest Thing Since Sliced Bread, Desserts with Benefits, Gallery, Contact Us, About」 `[실측]`
    - ⚠원본 동작: `?limit=50` → 400 `{"message": "limit cannot be higher than 20"}` `[실측]`
- **A2** ★ 종류를 골라 읽을 수 있다
  - 데이터셋
    - `?type=blog.BlogPage` → `total_count` 6, `?type=breads.BreadPage` → `total_count` 11 `[실측]`
    - `?type=no.Such` → 400 `{"message": "type doesn't exist"}` `[실측]`
    - ⚠원본 동작: `?type=blog.BlogPage&fields=date_published` → 400 `{"message": "unknown fields: date_published"}` — 모델에 공개 API 필드(`api_fields`)가 없다 `[실측]`
- **A3** ★ 페이지 하나 · 그림 목록을 읽을 수 있다
  - 데이터셋
    - `/api/v2/pages/62/` → 맨 위 키 「id, meta, title」, `title` 「Tracking Wild Yeast」, `meta` 키 「type, detail_url, html_url, slug, show_in_menus, seo_title, search_description, first_published_at, alias_of, parent, locale」, `meta.type` 「blog.BlogPage」, `slug` 「wild-yeast」, `html_url` `http://127.0.0.1:8000/blog/wild-yeast/`, `parent.id` 61 · `parent.title` 「Blog」 `[실측]`
    - `/api/v2/images/` → `meta.total_count` 37 `[실측]`
    - `/api/v2/pages/9999/` → 404 `{"message": "No Page matches the given query."}` `[실측]`

## D 데이터

- **D1** ★ DB의 페이지와 그림 수가 올리기 전과 같다 (마이그레이션 — StreamField JSON 변환 · 모델 경로 변경)
  - 데이터셋 (예제 데이터)
    - 페이지 31(뿌리 포함) — 블로그 글 6 · 빵 11 · 매장 6 `[실측]`
    - 그림 37 · 모음 4 · 태그 13 · 보낸 문의 1 `[실측]`
- **D2** ★ 실제 DB(`bakerydemodb`)를 올린 뒤에도 페이지 · 그림 수가 올리기 전과 같다
  - 데이터셋
    - 올리기 직전 `bakerydemodb` 의 수(그때 재서 `TEST/expected/D2-before.json`에 저장) → 올린 뒤 같은 수 `[정적]` — 셋업 직후 값은 페이지 31 · 그림 37(셋업 출력)이지만, 서버에서 검색 · 문의를 하면 기록이 늘 수 있어 올리기 직전에 다시 잰다
    - 이 줄은 테스트 DB가 아니라 실제 DB를 본다. 자동 테스트에 넣지 않고 4부 「실제 DB 올리기」에서 명령으로 확인한다

---

## 남은 [정적] 1줄

| 번호 | 줄 | 재는 때 |
|---|---|---|
| D2 | 실제 DB 올리기 전후 수 | 4부 「실제 DB 올리기」 직전 |

R2 · R3 · S3의 경계 줄은 2026-12-09 `feature-tests`가 원본(`.venv`)에서 실측해 `TEST/expected/`(`R2_bolani_ingredients` · `R3_thirteen` · `S3_pagination`)에 기록했다.

## 이 체크리스트에서 일부러 뺀 것

| 뺀 것 | 이유 |
|---|---|
| 관리 화면 `/admin/` · `/django-admin/` | 챌린지 범위 밖 |
| `/sitemap.xml` · `/documents/` | 유저 화면 · 요청한 외부 API가 아님 — 사람이 넣을지 정한다 |
| 매장 화면의 구글 지도 그림 | 외부 서비스(키 없음). 지도 좌표 링크는 L1에서 본다 |
| 이미지 렌디션 파일 이름 · HTML 클래스 | 구현 세부 — 올리기에서 바뀌어도 유저 결과는 같다 (`AGENTS.md` §4) |
| 서버(`DEBUG = True`)의 404 디버그 화면 | 개발용 화면 — 유저가 보는 404는 `DEBUG = False`의 `404.html`(M4) |
