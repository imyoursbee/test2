"""기능 중심 테스트의 공용 도구.

- 데이터: 원본 서버와 같은 예제 데이터(load_initial_data)를 임시 MEDIA_ROOT로 적재한다.
- 화면 읽기: 유저가 보는 글자 · 순서 · 링크만 뽑는다(HTML 구조 · 클래스에 기대지 않는다).
- 기대값: TEST/expected/<이름>.json 과 비교한다. CAPTURE_EXPECTED=1 이면 원본(Wagtail 2.16)에서만 한 번 기록한다.
- 시각 고정: 매장 영업 상태(is_open)의 datetime.now() 를 바꿔 끼운다.

모델은 앱 이름으로 불러온다(apps.get_model) — 판을 올려 모듈 경로가 바뀌어도 같은 테스트가 돈다.
"""

import contextlib
import datetime as _dt
import importlib
import json
import os
import re
import shutil
import tempfile
from io import StringIO
from pathlib import Path

from bs4 import BeautifulSoup
from django.apps import apps
from django.conf import settings
from django.core.management import call_command
from django.test import TestCase, override_settings

EXPECTED_DIR = Path(__file__).resolve().parent / "expected"
CAPTURE = os.environ.get("CAPTURE_EXPECTED") == "1"


# ---------------------------------------------------------------- 데이터

class BakeryTestCase(TestCase):
    """예제 데이터가 든 테스트 DB. 클래스마다 한 번 적재하고, 그림은 임시 폴더에 둔다."""

    @classmethod
    def setUpClass(cls):
        cls._media_dir = tempfile.mkdtemp(prefix="bakery-test-media-")
        cls._media_override = override_settings(MEDIA_ROOT=cls._media_dir)
        cls._media_override.enable()
        try:
            super().setUpClass()
        except Exception:
            cls._media_override.disable()
            shutil.rmtree(cls._media_dir, ignore_errors=True)
            raise

    @classmethod
    def tearDownClass(cls):
        try:
            super().tearDownClass()
        finally:
            cls._media_override.disable()
            shutil.rmtree(cls._media_dir, ignore_errors=True)

    @classmethod
    def setUpTestData(cls):
        # 원본 서버의 셋업과 같은 명령(그림 복사 · 픽스처 · 검색 색인). 명령의 print 출력은 숨긴다
        with contextlib.redirect_stdout(StringIO()):
            call_command("load_initial_data", stdout=StringIO())


def model(label):
    """'breads.BreadPage' 같은 이름으로 모델을 가져온다."""
    return apps.get_model(label)


# ---------------------------------------------------------------- 화면 읽기

def norm(text):
    return " ".join((text or "").split())


def soup_of(response):
    return BeautifulSoup(response.content.decode("utf-8"), "html.parser")


def text_of(el):
    return norm(el.get_text(" ")) if el is not None else None


def main_of(response):
    soup = soup_of(response)
    return soup.find("main") or soup.body or soup


def main_text(response):
    return text_of(main_of(response))


def first_words(text, n):
    return " ".join((text or "").split()[:n])


def links_in(el, pattern=None):
    """el 안의 링크를 [글자, 주소] 목록으로. pattern 이 있으면 주소가 맞는 것만."""
    out = []
    if el is None:
        return out
    for a in el.find_all("a", href=True):
        href = a["href"]
        if pattern and not re.search(pattern, href):
            continue
        out.append([text_of(a), href])
    return out


def page_items(el, pattern):
    """주소가 pattern 에 맞는 링크를 화면 순서대로, 같은 주소는 한 번만 — [주소, 제목, 링크 글자 전체]."""
    seen = {}
    order = []
    for a in el.find_all("a", href=True):
        href = a["href"]
        if not re.search(pattern, href):
            continue
        heading = a.find(["h1", "h2", "h3", "h4"])
        title = text_of(heading) if heading else text_of(a)
        if href not in seen:
            seen[href] = [href, title, text_of(a)]
            order.append(href)
        elif not seen[href][1] and title:
            seen[href][1] = title
            seen[href][2] = text_of(a)
    return [seen[h] for h in order]


def element_by_label(soup, label):
    """접근성 이름(aria-label)으로 화면 영역을 찾는다."""
    return soup.find(attrs={"aria-label": label})


def redirect_of(response):
    return [response.status_code, response.get("Location")]


# ---------------------------------------------------------------- 기대값

def _roundtrip(value):
    return json.loads(json.dumps(value, ensure_ascii=False))


def expect(testcase, key, observed):
    """observed 를 TEST/expected/<key>.json 과 비교한다."""
    path = EXPECTED_DIR / f"{key}.json"
    observed = _roundtrip(observed)
    if CAPTURE:
        import wagtail

        if not wagtail.__version__.startswith("2.16"):
            raise RuntimeError(
                f"기대값은 원본(Wagtail 2.16)에서만 기록한다 — 지금 Wagtail {wagtail.__version__}"
            )
        if path.exists():
            raise RuntimeError(f"기대값은 한 번만 기록한다 — 이미 있음: {path.name}")
        EXPECTED_DIR.mkdir(exist_ok=True)
        path.write_text(json.dumps(observed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return
    if not path.exists():
        testcase.fail(f"기대값 파일이 없다: TEST/expected/{path.name} (원본에서 CAPTURE_EXPECTED=1 로 기록)")
    expected = json.loads(path.read_text(encoding="utf-8"))
    testcase.assertEqual(observed, expected, f"원본 출력(TEST/expected/{path.name})과 다르다")


# ---------------------------------------------------------------- 검색 기록 · 시각

def query_hits(text):
    """검색어의 조회 수 — 검색 기록 모델이 옮겨져도(6.0) 같은 값을 읽는다."""
    for module_name in ("wagtail.contrib.search_promotions.models", "wagtail.search.models"):
        try:
            query_model = getattr(importlib.import_module(module_name), "Query")
        except (ImportError, AttributeError):
            continue
        return query_model.get(text).hits
    raise LookupError("검색 기록 모델 Query 를 찾지 못했다")


@contextlib.contextmanager
def frozen_now(moment):
    """매장 모델이 쓰는 datetime.now() 를 moment 로 고정한다(앱 코드는 고치지 않는다)."""
    locations = importlib.import_module("bakerydemo.locations.models")

    class FrozenDateTime(_dt.datetime):
        @classmethod
        def now(cls, tz=None):
            return moment if tz is None else moment.replace(tzinfo=tz)

    original = getattr(locations, "datetime")
    locations.datetime = FrozenDateTime
    try:
        yield
    finally:
        locations.datetime = original


def media_file_exists(url):
    """그림 주소(/media/…)가 가리키는 파일이 MEDIA_ROOT 에 있는가."""
    media_url = settings.MEDIA_URL
    if not url.startswith(media_url):
        return False
    return (Path(settings.MEDIA_ROOT) / url[len(media_url):]).is_file()
