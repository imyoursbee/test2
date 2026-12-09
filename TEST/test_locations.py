"""L 매장 (TEST/checklist.md L1–L3)."""

import datetime

from TEST.support import BakeryTestCase, expect, frozen_now, links_in, main_of, main_text, page_items, text_of

OPEN = "This location is currently open"
CLOSED = "Sorry, this location is currently closed"


def hours_of(response):
    """「Opening hours」부터 「Address」 앞까지의 글자."""
    text = main_text(response)
    start = text.find("Opening hours")
    end = text.find("Address", start)
    return text[start:end].strip() if start >= 0 else None


def open_state(response):
    text = main_text(response)
    return "open" if OPEN in text else "closed" if CLOSED in text else None


class LocationsTest(BakeryTestCase):
    # 매장 목록은 이름순이고, 매장마다 주소와 지도 링크가 보인다 (⚠원본 동작: Hof < Höfn)
    def test_l1_list_addresses_maps(self):
        response = self.client.get("/locations/")
        main = main_of(response)
        observed = {
            "locations": page_items(main, r"^/locations/[^/]+/$"),
            "addresses": [text_of(a) for a in main.find_all("address")],
            "maps": links_in(main, r"google\.com/maps"),
        }
        expect(self, "L1_locations", observed)

    # 매장 화면에 요일별 영업시간이 보이고, 쉬는 날은 「Closed」다
    def test_l2_opening_hours(self):
        observed = {slug: hours_of(self.client.get(f"/locations/{slug}/")) for slug in ("reykjavik", "london")}
        expect(self, "L2_hours", observed)

    # 매장 화면 위에 지금 영업 중인지 문구가 보인다 (시각 고정 · 경계 · ⚠원본 동작: 화 · 목 늘 닫힘)
    def test_l3_open_state_at_fixed_times(self):
        moments = [
            "2019-02-11 10:00",  # 월
            "2019-02-11 08:59",
            "2019-02-11 09:00",
            "2019-02-11 18:00",
            "2019-02-11 18:01",
            "2019-02-12 10:00",  # 화
            "2019-02-14 10:00",  # 목
            "2019-02-17 10:00",  # 일
        ]
        observed = {}
        for slug in ("reykjavik", "london"):
            for moment in moments:
                with frozen_now(datetime.datetime.strptime(moment, "%Y-%m-%d %H:%M")):
                    observed[f"{slug} {moment}"] = open_state(self.client.get(f"/locations/{slug}/"))
        expect(self, "L3_open_state", observed)
