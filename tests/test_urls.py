from linkcheck.urls import extract_urls, dedupe_urls, filter_valid_urls

def test_markdown_linkinden_url_yakalar():
    metin = "[Google](https://www.google.com)"
    assert extract_urls(metin) == ["https://www.google.com"]


def test_yinelenen_urlleri_tekillestir():
    urls = ["https://www.google.com","https://www.netflix.com","https://www.google.com"]
    assert dedupe_urls(urls) == ["https://www.google.com","https://www.netflix.com"]


def test_gecersiz_urlleri_eler():
    urls = ["htp://google.com","hhtps://www.facebook.com","https://www.linkedin.com"]
    assert filter_valid_urls(urls) == ["https://www.linkedin.com"]


def test_ciplak_urlyi_yakalar():
    metin = "Ilan Linki: https://kariyer.net/ilan/123 burada."
    assert extract_urls(metin) == ["https://kariyer.net/ilan/123"]


def test_tablo_ayiricisini_urlye_katmaz():
    metin = "| Kaynak URL | https://a.com/ilan/1|"
    assert extract_urls(metin) == ["https://a.com/ilan/1"]