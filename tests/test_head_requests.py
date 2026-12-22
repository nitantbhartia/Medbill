from fastapi.testclient import TestClient

from main import app

client = TestClient(app, follow_redirects=False)


def test_public_pages_answer_head_like_get_without_a_body():
    for path in ("/", "/guides/", "/sitemap.xml", "/robots.txt"):
        head = client.head(path)
        assert head.status_code == 200 and head.content == b"", path
    assert client.head("/no-such-page").status_code == 404
    assert client.head("/guides").status_code == 301


def test_private_paths_are_left_alone():
    assert client.head("/api/scan").status_code == 405
    assert client.head("/my-bills").status_code == 405
