"""B 블로그 (TEST/checklist.md B1–B4)."""

from TEST.support import (
    BakeryTestCase, expect, first_words, links_in, main_of, main_text, page_items, redirect_of, soup_of, text_of,
)

POST = r"^/blog/(?!tags/)[^/]+/$"


def posts_of(response):
    return page_items(main_of(response), POST)


class BlogTest(BakeryTestCase):
    # 블로그 목록은 발행일 최신순이고, 글마다 날짜 · 글쓴이가 보인다
    def test_b1_list_order_date_author(self):
        expect(self, "B1_blog_list", posts_of(self.client.get("/blog/")))

    # 태그를 누르면 그 태그의 글만 남고, 없는 태그는 블로그로 돌아가며 안내가 뜬다 (⚠원본 동작: 트리 순서)
    def test_b2_tag_yeast(self):
        response = self.client.get("/blog/tags/yeast/")
        observed = {"status": response.status_code, "start": first_words(main_text(response), 6), "posts": posts_of(response)}
        expect(self, "B2_tag_yeast", observed)

    # 태그를 누르면 그 태그의 글만 남고, 없는 태그는 블로그로 돌아가며 안내가 뜬다 (글 1개)
    def test_b2_tag_dessert(self):
        response = self.client.get("/blog/tags/dessert/")
        observed = {"status": response.status_code, "start": first_words(main_text(response), 6), "posts": posts_of(response)}
        expect(self, "B2_tag_dessert", observed)

    # 태그를 누르면 그 태그의 글만 남고, 없는 태그는 블로그로 돌아가며 안내가 뜬다 (글 없는 태그)
    def test_b2_tag_without_posts(self):
        response = self.client.get("/blog/tags/pie/")
        observed = {"status": response.status_code, "posts": posts_of(response), "text": main_text(response)}
        expect(self, "B2_tag_pie", observed)

    # 태그를 누르면 그 태그의 글만 남고, 없는 태그는 블로그로 돌아가며 안내가 뜬다 (없는 태그)
    def test_b2_unknown_tag_redirects_with_message(self):
        first = self.client.get("/blog/tags/nope/")
        followed = self.client.get("/blog/tags/nope/", follow=True)
        alerts = [text_of(el) for el in soup_of(followed).find_all(attrs={"role": "alert"})]
        expect(self, "B2_tag_unknown", {"redirect": redirect_of(first), "alerts": alerts})

    # 블로그 목록 위 태그 단추는 쓰인 태그만 이름순으로 한 번씩 보인다 (⚠원본 동작: 끝 / 없는 링크 → 301)
    def test_b3_tag_buttons(self):
        main = main_of(self.client.get("/blog/"))
        tags = links_in(main, r"/blog/tags/")
        follow = redirect_of(self.client.get(tags[0][1])) if tags else None
        expect(self, "B3_tag_buttons", {"tags": tags, "first_tag_link": follow})

    # 블로그 글 화면에 소개 · 글쓴이 · 날짜 · 본문 · 태그가 보인다
    def test_b4_post_page(self):
        response = self.client.get("/blog/wild-yeast/")
        main = main_of(response)
        observed = {
            "status": response.status_code,
            "h1": [text_of(h) for h in main.find_all("h1")],
            "start": first_words(text_of(main), 120),
            "tags": links_in(main, r"/blog/tags/"),
        }
        expect(self, "B4_post", observed)
