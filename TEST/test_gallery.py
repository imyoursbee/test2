"""G 갤러리 · 소개 (TEST/checklist.md G1–G2)."""

from TEST.support import BakeryTestCase, expect, first_words, main_of, media_file_exists, text_of


class GalleryTest(BakeryTestCase):
    # 갤러리에 「Bakeries」 모음의 그림이 제목과 함께 보인다 (그림 파일은 이름이 아니라 「있다」만 본다)
    def test_g1_gallery(self):
        main = main_of(self.client.get("/gallery/"))
        figures = main.find_all("figure")
        observed = {
            "intro": first_words(text_of(main), 12),
            "captions": [text_of(f.find("figcaption")) for f in figures],
            "images_exist": [media_file_exists(f.find("img")["src"]) if f.find("img") else False for f in figures],
        }
        expect(self, "G1_gallery", observed)

    # 소개 화면이 열리고 제목 · 본문이 보인다
    def test_g2_about(self):
        response = self.client.get("/about/")
        main = main_of(response)
        observed = {
            "status": response.status_code,
            "h1": [text_of(h) for h in main.find_all("h1")],
            "start": first_words(text_of(main), 40),
        }
        expect(self, "G2_about", observed)
