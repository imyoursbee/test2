"""A 외부 연동 API (TEST/checklist.md A1–A3) — 응답의 항목 이름과 값 전체를 원본과 견준다."""

import json

from TEST.support import BakeryTestCase, expect


class ApiTest(BakeryTestCase):
    def call(self, url):
        response = self.client.get(url)
        try:
            body = json.loads(response.content.decode("utf-8"))
        except ValueError:
            body = response.content.decode("utf-8")[:300]
        return {"status": response.status_code, "body": body}

    # /api/v2/pages/ 응답의 항목 이름과 값이 그대로다
    def test_a1_pages_list(self):
        expect(self, "A1_pages", self.call("/api/v2/pages/"))

    # /api/v2/pages/ 응답의 항목 이름과 값이 그대로다 (다음 쪽)
    def test_a1_pages_offset(self):
        expect(self, "A1_pages_offset20", self.call("/api/v2/pages/?offset=20"))

    # /api/v2/pages/ 응답의 항목 이름과 값이 그대로다 (⚠원본 동작: limit 20 상한)
    def test_a1_pages_limit_over_max(self):
        expect(self, "A1_pages_limit50", self.call("/api/v2/pages/?limit=50"))

    # 종류를 골라 읽을 수 있다 (⚠원본 동작: fields 거부)
    def test_a2_type_filters(self):
        observed = {
            url: self.call(url)
            for url in (
                "/api/v2/pages/?type=blog.BlogPage",
                "/api/v2/pages/?type=breads.BreadPage",
                "/api/v2/pages/?type=no.Such",
                "/api/v2/pages/?type=blog.BlogPage&fields=date_published",
            )
        }
        expect(self, "A2_types", observed)

    # 페이지 하나 · 그림 목록을 읽을 수 있다
    def test_a3_page_detail(self):
        expect(self, "A3_page62", self.call("/api/v2/pages/62/"))

    # 페이지 하나 · 그림 목록을 읽을 수 있다
    def test_a3_images_and_missing_page(self):
        observed = {
            "images": self.call("/api/v2/images/"),
            "missing_page": self.call("/api/v2/pages/9999/"),
        }
        expect(self, "A3_images_missing", observed)
