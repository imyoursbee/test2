"""H 홈 (TEST/checklist.md H1–H2)."""

import re

from TEST.support import BakeryTestCase, expect, first_words, main_of, text_of


class HomeTest(BakeryTestCase):
    # 홈 첫머리에 제목 · 소개 · 안내 링크가 보인다
    def test_h1_hero_and_promo(self):
        main = main_of(self.client.get("/"))
        cta = [[text_of(a), a["href"]] for a in main.find_all("a", href=True) if text_of(a) == "Learn more about Wagtail"]
        observed = {
            "h1": [text_of(h) for h in main.find_all("h1")],
            "headings": [text_of(h) for h in main.find_all(["h2", "h3"])],
            "start": first_words(text_of(main), 60),
            "cta": cta,
        }
        expect(self, "H1_hero", observed)

    # 홈의 세 소개 칸에 각 섹션의 하위 페이지가 정해진 수까지 트리 순서로 보인다
    def test_h2_featured_sections(self):
        main = main_of(self.client.get("/"))
        sections = {}
        current = None
        for el in main.find_all(["h2", "a"]):
            if el.name == "h2":
                current = text_of(el)
                sections[current] = []
                continue
            if current is None or not el.get("href"):
                continue
            href = el["href"]
            if not re.fullmatch(r"/(breads|locations|blog)/[^/]+/", href):
                continue
            title = text_of(el)
            known = [row for row in sections[current] if row[0] == href]
            if known:
                if not known[0][1] and title:
                    known[0][1] = title
            else:
                sections[current].append([href, title])
        expect(self, "H2_featured", sections)
