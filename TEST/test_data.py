"""D 데이터 — DB의 페이지와 그림 수가 그대로다 (TEST/checklist.md D1).

D2(실제 DB를 올린 뒤 수)는 테스트 DB가 아니라 실제 DB를 보므로 4부 「실제 DB 올리기」에서 명령으로 확인한다.
"""

from TEST.support import BakeryTestCase, expect, model


class DataTest(BakeryTestCase):
    # 예제 데이터 — 페이지 31(블로그 글 6 · 빵 11 · 매장 6) · 그림 37 · 모음 4 · 태그 13 · 보낸 문의 1
    def test_d1_sample_data_counts(self):
        counts = {
            "pages": model("wagtailcore.Page").objects.count(),
            "blog_pages": model("blog.BlogPage").objects.count(),
            "bread_pages": model("breads.BreadPage").objects.count(),
            "location_pages": model("locations.LocationPage").objects.count(),
            "live_pages": model("wagtailcore.Page").objects.filter(live=True).count(),
            "images": model("wagtailimages.Image").objects.count(),
            "collections": model("wagtailcore.Collection").objects.count(),
            "tags": model("taggit.Tag").objects.count(),
            "form_submissions": model("wagtailforms.FormSubmission").objects.count(),
            "bread_ingredients": model("breads.BreadIngredient").objects.count(),
            "bread_types": model("breads.BreadType").objects.count(),
            "countries": model("breads.Country").objects.count(),
            "people": model("base.People").objects.count(),
        }
        expect(self, "D1_counts", counts)
