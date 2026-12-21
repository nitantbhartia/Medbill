"""A price file address comes from a hospital's website: only http(s) is ever fetched."""

import pytest

import price_file_loader


@pytest.mark.parametrize("url", ["file:///etc/passwd", "ftp://example.com/x.csv", "", "  /etc/passwd"])
def test_download_refuses_anything_but_a_web_address(tmp_path, url):
    with pytest.raises(ValueError):
        price_file_loader.download_price_file(url, str(tmp_path / "f.csv"))
    assert not (tmp_path / "f.csv").exists()


def test_listed_price_file_skips_a_site_that_is_not_a_web_address():
    assert price_file_loader.listed_price_file("file:///etc", "Main") is None
