import io
import sys

from linkcheck.__main__ import main


def test_cikti_turkce_karakteri_desteklemeyen_konsolda_cokmez(tmp_path, monkeypatch):
    """Windows'ta çıktı pipe'a veya dosyaya yönlendirilince Python cp1252 kullanır.

    ENGEL durumunda rapora "isteğini" satırı eklenir; 'ğ' cp1252'de olmadığı
    için script UnicodeEncodeError ile çökmemeli.
    """
    dosya = tmp_path / "ilan.md"
    dosya.write_text("Kaynak: https://linkedin.com/jobs/view/1/", encoding="utf-8")
    cp1252_stdout = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
    monkeypatch.setattr(sys, "stdout", cp1252_stdout)

    kod = main([str(dosya)], fetch=lambda url: 999)  # 999 = LinkedIn bot engeli

    cp1252_stdout.flush()
    cikti = cp1252_stdout.buffer.getvalue().decode("utf-8")
    assert kod == 0
    assert "[ENGEL]" in cikti
    assert "isteğini" in cikti
