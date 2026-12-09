"""M 메뉴 · 공통 틀 (TEST/checklist.md M1–M4)."""

from TEST.support import (
    BakeryTestCase, element_by_label, expect, links_in, main_text, redirect_of, soup_of, text_of,
)


def menu_of(response):
    """위 메뉴(접근성 이름 「Primary site navigation」)의 [글자, 주소]와 현재 위치로 표시된 글자."""
    nav = element_by_label(soup_of(response), "Primary site navigation")
    if nav is None:
        return None
    items = links_in(nav)
    active = []
    for li in nav.find_all("li"):
        a = li.find("a")
        if a is None:
            continue
        if "active" in (li.get("class") or []) or a.get("aria-current"):
            active.append(text_of(a))
    return {"items": items, "active": active}


def breadcrumb_of(response):
    """빵 부스러기(접근성 이름 「breadcrumb」)의 줄마다 [글자, 주소 또는 None]."""
    nav = element_by_label(soup_of(response), "breadcrumb")
    if nav is None:
        return None
    rows = []
    for li in nav.find_all("li"):
        a = li.find("a", href=True)
        rows.append([text_of(li), a["href"] if a else None])
    return rows


class MenuTest(BakeryTestCase):
    # 모든 화면의 위 메뉴에 6개 항목이 이 순서로 보이고, 누르면 그 화면으로 간다
    def test_m1_menu_on_home(self):
        expect(self, "M1_menu_home", menu_of(self.client.get("/")))

    # 모든 화면의 위 메뉴에 6개 항목이 이 순서로 보이고, 누르면 그 화면으로 간다
    def test_m1_menu_on_blog_post_marks_blog(self):
        expect(self, "M1_menu_blog_post", menu_of(self.client.get("/blog/wild-yeast/")))

    # 모든 화면의 위 메뉴에 6개 항목이 이 순서로 보이고, 누르면 그 화면으로 간다 (로고 → 홈)
    def test_m1_logo_goes_home(self):
        soup = soup_of(self.client.get("/breads/"))
        logo = [[text_of(a), a["href"]] for a in soup.find_all("a", href=True) if text_of(a) == "The Wagtail Bakery"]
        expect(self, "M1_logo", logo)

    # 좁은 화면에서 ☰ 단추를 누르면 메뉴가 열린다 (자동: 단추가 있고 그 단추가 여는 영역에 메뉴 링크가 있다)
    def test_m2_mobile_menu_button_targets_menu(self):
        soup = soup_of(self.client.get("/"))
        button = soup.find(attrs={"aria-label": "Mobile menu"})
        target_links = None
        if button is not None:
            target = button.get("data-target") or button.get("data-bs-target") or button.get("aria-controls")
            target_id = (target or "").lstrip("#")
            region = soup.find(id=target_id) if target_id else None
            target_links = links_in(region) if region is not None else None
        expect(self, "M2_mobile_button", {"button": button is not None, "opens_links": target_links})

    # 홈이 아닌 화면 위에 빵 부스러기가 보이고, 홈에는 보이지 않는다
    def test_m3_breadcrumbs(self):
        observed = {
            "/blog/wild-yeast/": breadcrumb_of(self.client.get("/blog/wild-yeast/")),
            "/": breadcrumb_of(self.client.get("/")),
        }
        expect(self, "M3_breadcrumbs", observed)

    # 홈이 아닌 화면 위에 빵 부스러기가 보이고, 홈에는 보이지 않는다 (경계: 홈 바로 아래 섹션 화면)
    def test_m3_breadcrumbs_on_section_pages(self):
        observed = {url: breadcrumb_of(self.client.get(url)) for url in ("/blog/", "/breads/")}
        expect(self, "M3_breadcrumbs_section", observed)

    # 없는 주소는 404 화면이고, 모든 화면 아래에 푸터 글이 보인다
    def test_m4_not_found_page(self):
        response = self.client.get("/no-such-page/")
        expect(self, "M4_404", {"status": response.status_code, "text": main_text(response)})

    # 없는 주소는 404 화면이고, 모든 화면 아래에 푸터 글이 보인다
    def test_m4_footer_text(self):
        footer = soup_of(self.client.get("/")).find("footer")
        expect(self, "M4_footer", {"text": text_of(footer), "links": links_in(footer)})

    # ⚠원본 동작: 머리의 검색 폼이 /search(끝 / 없음)로 보내 /search/ 로 301
    def test_m4_header_search_redirects(self):
        soup = soup_of(self.client.get("/"))
        form = soup.find("form", attrs={"role": "search"})
        observed = {
            "form_action": form.get("action") if form else None,
            "redirect": redirect_of(self.client.get("/search?q=bread")),
        }
        expect(self, "M4_search_redirect", observed)
