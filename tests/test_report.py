from linkcheck.report import CheckResult, check_urls, format_report, index_urls


def fake_fetch_factory(responses):
    """URL -> durum kodu (veya fırlatılacak exception) eşlemesinden fake fetch üretir.

    Çağrılan URL'leri `calls` listesinde biriktirir; böylece kaç istek
    atıldığını da test edebiliriz. Gerçek ağa hiç çıkılmaz.
    """
    calls = []

    def fake_fetch(url):
        calls.append(url)
        result = responses[url]
        if isinstance(result, Exception):
            raise result
        return result

    return fake_fetch, calls


def test_ayni_url_iki_dosyada_gecerse_tek_kez_listelenir():
    docs = {
        "ilan-analizi.md": "Kaynak: https://a.com/ilan ve [repo](https://github.com/x/y)",
        "basvuru-taslaklari.md": "Bkz. https://github.com/x/y.",
    }
    index = index_urls(docs)
    assert list(index) == ["https://a.com/ilan", "https://github.com/x/y"]
    assert index["https://github.com/x/y"] == ["ilan-analizi.md", "basvuru-taslaklari.md"]


def test_gecersiz_urller_indekse_girmez():
    docs = {"a.md": "ftp://x.com ve https:// ve https://ok.com"}
    assert list(index_urls(docs)) == ["https://ok.com"]


def test_check_urls_fake_fetch_ile_durumlari_siniflandirir():
    fetch, calls = fake_fetch_factory({
        "https://ok.com": 200,
        "https://olu.com": 404,
        "https://linkedin.com/jobs/1": 999,
        "https://yok.invalid": OSError("dns"),
    })
    index = {
        "https://ok.com": ["a.md"],
        "https://olu.com": ["a.md"],
        "https://linkedin.com/jobs/1": ["a.md"],
        "https://yok.invalid": ["a.md"],
    }

    results = check_urls(index, fetch=fetch)

    assert [r.state for r in results] == ["OK", "KIRIK", "ENGEL", "HATA"]
    assert sorted(calls) == sorted(index)  # her URL tam bir kez istendi
    assert results[3].error == "OSError"


def test_format_report_ozet_satiri():
    results = [
        CheckResult("https://a.com", status=200, files=["x.md"]),
        CheckResult("https://b.com", status=404, files=["x.md"]),
    ]
    report = format_report(results)
    assert "Toplam 2 URL: 1 OK, 0 ENGEL, 1 KIRIK, 0 HATA" in report
    assert "[KIRIK] 404" in report
