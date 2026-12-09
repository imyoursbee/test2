"""R 빵 (TEST/checklist.md R1–R3)."""

import datetime

from django.utils import timezone

from TEST.support import BakeryTestCase, element_by_label, expect, main_of, main_text, model, page_items, soup_of, text_of

BREAD = r"^/breads/[^/]+/$"


def breads_of(response):
    return page_items(main_of(response), BREAD)


def pagination_of(response):
    return text_of(element_by_label(soup_of(response), "Pagination"))


class BreadsTest(BakeryTestCase):
    # 빵 목록에 빵마다 원산지와 종류가 보이고, 첫 발행이 최신인 것부터 나온다
    def test_r1_list(self):
        expect(self, "R1_bread_list", breads_of(self.client.get("/breads/")))

    # 빵 화면에 원산지 · 종류가 보이고, 재료가 없으면 재료 칸이 없다
    def test_r2_bread_page_without_ingredients(self):
        expect(self, "R2_bolani", main_text(self.client.get("/breads/bolani/")))

    # 빵 화면에 원산지 · 종류가 보이고, 재료가 없으면 재료 칸이 없다 (경계: 재료 2개를 더함)
    def test_r2_bread_page_with_ingredients(self):
        ingredient = model("breads.BreadIngredient")
        bolani = model("breads.BreadPage").objects.get(slug="bolani")
        bolani.ingredients.add(ingredient.objects.create(name="Flour"), ingredient.objects.create(name="Water"))
        bolani.save()
        expect(self, "R2_bolani_ingredients", main_text(self.client.get("/breads/bolani/")))

    # 빵 목록 쪽 넘김: 한 쪽에 12개, 잘못된 쪽 번호는 첫 쪽 · 끝 쪽으로 간다 (⚠원본 동작: 쪽 하나인데 막대)
    def test_r3_invalid_page_numbers(self):
        observed = {}
        for query in ("?page=abc", "?page=99"):
            response = self.client.get("/breads/" + query)
            observed[query] = {"titles": [row[1] for row in breads_of(response)], "pagination": pagination_of(response)}
        expect(self, "R3_invalid_pages", observed)

    # 빵 목록 쪽 넘김: 한 쪽에 12개 (경계: 빵 13개 → 1쪽 12 · 2쪽 1)
    def test_r3_thirteen_breads(self):
        bread_page = model("breads.BreadPage")
        index = model("breads.BreadsIndexPage").objects.get(slug="breads")
        start = timezone.now()
        for number in (1, 2):
            page = bread_page(title=f"Test bread {number}", slug=f"test-bread-{number}")
            index.add_child(instance=page)
            page.first_published_at = start + datetime.timedelta(minutes=number)
            page.save()
        observed = {}
        for query in ("", "?page=2"):
            response = self.client.get("/breads/" + query)
            observed[query or "page1"] = {"titles": [row[1] for row in breads_of(response)], "pagination": pagination_of(response)}
        expect(self, "R3_thirteen", observed)
