import io
import re

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from guides import get_guide_slugs
from main import app

client = TestClient(app)


@pytest.mark.parametrize("path", ["/", "/scan", f"/guides/{get_guide_slugs()[0]}/"])
def test_a_shared_link_has_one_picture_that_social_apps_can_show(path):
    pictures = re.findall(r'property="og:image" content="([^"]+)"', client.get(path).text)
    assert len(pictures) == 1 and pictures[0].endswith(".png")
    picture = client.get("/" + pictures[0].split("/", 3)[3])
    assert picture.headers["content-type"] == "image/png"
    assert Image.open(io.BytesIO(picture.content)).size == (1200, 630)


def test_unknown_pages_have_no_picture():
    assert client.get("/og/no-such-guide.png").status_code == 404
