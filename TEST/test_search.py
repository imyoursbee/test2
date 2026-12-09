"""S 검색 (TEST/checklist.md S1–S3)."""

import datetime

from django.utils import timezone

from TEST.support import BakeryTestCase, expect, links_in, main_of, main_text, model, query_hits


def results_of(response):
    main = main_of(response)
    return {"text": main_text(response), "links": links_in(main)}


class SearchTest(BakeryTestCase):
    # 검색하면 맞는 블로그 글 · 빵 · 매장이 종류 이름과 함께 나온다 (⚠원본 동작: 「Bread」 뒤 쌍점 없음)
    def test_s1_results(self):
        observed = {q: results_of(self.client.get("/search/", {"q": q})) for q in ("bread", "Anpan", "Laugavegur")}
        expect(self, "S1_results", observed)

    # 검색어가 없거나 맞는 것이 없으면 안내가 보인다
    def test_s2_empty_and_no_match(self):
        observed = {
            "empty": main_text(self.client.get("/search/")),
            "no_match": main_text(self.client.get("/search/", {"q": "zzqqxx"})),
        }
        expect(self, "S2_messages", observed)

    # 검색하면 검색어 기록이 하나 늘고, 결과는 한 쪽에 10개다 (조회 수)
    def test_s3_query_hits(self):
        before = query_hits("Anpan")
        self.client.get("/search/", {"q": "Anpan"})
        self.client.get("/search/", {"q": "Anpan"})
        expect(self, "S3_hits", {"added": query_hits("Anpan") - before})

    # 검색하면 검색어 기록이 하나 늘고, 결과는 한 쪽에 10개다 (경계: 결과 11개 · 잘못된 쪽)
    def test_s3_pagination(self):
        bread_page = model("breads.BreadPage")
        index = model("breads.BreadsIndexPage").objects.get(slug="breads")
        start = timezone.now()
        for number in range(1, 12):
            page = bread_page(title=f"Zzpaged loaf {number:02d}", slug=f"zzpaged-loaf-{number:02d}")
            index.add_child(instance=page)
            page.first_published_at = start + datetime.timedelta(minutes=number)
            page.save()
        observed = {}
        for page_number in ("1", "2", "99", "abc"):
            response = self.client.get("/search/", {"q": "Zzpaged", "page": page_number})
            observed[page_number] = [text for text, href in links_in(main_of(response))]
        expect(self, "S3_pagination", observed)
