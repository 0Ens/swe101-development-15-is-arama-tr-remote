"""Markdown metninden URL çıkarma, tekilleştirme ve geçersiz URL eleme.

Bu modüldeki fonksiyonlar saftır: ağa çıkmaz, dosya okumaz.
"""

import re
from urllib.parse import urlparse

# http:// veya https:// ile başlayan, boşluk, köşeli/açılı parantez, tırnak
# ve markdown tablo ayırıcısı (|) içermeyen her şeyi yakalar. Hem [yazı](url)
# hem <url> hem de çıplak URL bu desenle bulunur; markdown'a özgü kapanış
# karakterleri aşağıda kırpılır.
_URL_PATTERN = re.compile(r"https?://[^\s<>\[\]\"'`|]+", re.IGNORECASE)

# URL'nin sonuna yapışmış olabilecek, URL'ye ait olmayan noktalama.
_TRAILING_PUNCT = ".,;:!?*_"


def _strip_trailing(url: str) -> str:
    """Sondaki noktalama işaretlerini ve dengesiz kapanış parantezini kırpar."""
    while url:
        last = url[-1]
        if last in _TRAILING_PUNCT:
            url = url[:-1]
        # [yazı](https://a.com) -> "https://a.com)" yakalanır; ')' fazlaysa at.
        # Ama https://tr.wikipedia.org/wiki/Python_(dil) gibi dengeli olanı koru.
        elif last == ")" and url.count(")") > url.count("("):
            url = url[:-1]
        else:
            break
    return url


def extract_urls(text: str) -> list[str]:
    """Metindeki tüm http/https URL'lerini göründükleri sırayla döndürür.

    Markdown linklerini ([yazı](url)), açılı parantezli linkleri (<url>) ve
    çıplak URL'leri yakalar. Tekilleştirme yapmaz; bkz. dedupe_urls.
    """
    urls = []
    for match in _URL_PATTERN.finditer(text):
        url = _strip_trailing(match.group(0))
        if url:
            urls.append(url)
    return urls


def dedupe_urls(urls: list[str]) -> list[str]:
    """Yinelenen URL'leri ilk görülme sırasını koruyarak çıkarır."""
    return list(dict.fromkeys(urls))


def filter_valid_urls(urls: list[str]) -> list[str]:
    """Şeması http/https olan ve host'u bulunan URL'leri bırakır, gerisini eler."""
    valid = []
    for url in urls:
        try:
            parsed = urlparse(url)
        except ValueError:
            continue
        if parsed.scheme in ("http", "https") and parsed.netloc:
            valid.append(url)
    return valid
