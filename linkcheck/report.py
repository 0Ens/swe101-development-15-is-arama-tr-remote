"""URL'leri dosyalardan toplama, HTTP durumlarını kontrol etme ve rapor üretme.

HTTP isteği `fetch` parametresiyle dışarıdan verilir (dependency injection);
testlerde gerçek ağ yerine sahte (fake) bir fonksiyon kullanılır.
"""

from __future__ import annotations

import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from typing import Callable

from linkcheck.urls import dedupe_urls, extract_urls, filter_valid_urls

# fetch(url) -> HTTP durum kodu. Ağ hatasında exception fırlatır.
Fetch = Callable[[str], int]

USER_AGENT = "Mozilla/5.0 (compatible; linkcheck/1.0)"

# Bu kodlar çoğu zaman linkin ölü olduğunu değil, sitenin bot isteğini
# engellediğini gösterir (LinkedIn 999 döner). Tarayıcıda elle kontrol et.
BLOCKED_CODES = {401, 403, 429, 999}


@dataclass
class CheckResult:
    url: str
    status: int | None = None
    error: str | None = None
    files: list[str] = field(default_factory=list)

    @property
    def state(self) -> str:
        if self.error is not None or self.status is None:
            return "HATA"
        if self.status in BLOCKED_CODES:
            return "ENGEL"
        if 200 <= self.status < 400:
            return "OK"
        return "KIRIK"


def index_urls(docs: dict[str, str]) -> dict[str, list[str]]:
    """{dosya_adı: metin} -> {url: [geçtiği dosyalar]}.

    URL'ler ilk görülme sırasıyla tekilleştirilir; aynı URL birden fazla
    dosyada geçerse bir kez kontrol edilir ama tüm dosyaları kaydedilir.
    """
    index: dict[str, list[str]] = {}
    for name, text in docs.items():
        for url in dedupe_urls(filter_valid_urls(extract_urls(text))):
            index.setdefault(url, []).append(name)
    return index


def default_fetch(url: str, timeout: float = 10.0) -> int:
    """Gerçek HTTP isteği: önce HEAD, sunucu desteklemezse GET dener."""
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(
            url, method=method, headers={"User-Agent": USER_AGENT}
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status
        except urllib.error.HTTPError as exc:
            # Bazı siteler HEAD'i reddeder; GET ile tekrar dene.
            if method == "HEAD" and exc.code in (403, 404, 405, 501):
                continue
            return exc.code
    raise RuntimeError("unreachable")


def check_urls(
    index: dict[str, list[str]], fetch: Fetch = default_fetch, workers: int = 8
) -> list[CheckResult]:
    """Her URL'yi `fetch` ile kontrol eder; sonuçları giriş sırasıyla döndürür."""

    def check(item: tuple[str, list[str]]) -> CheckResult:
        url, files = item
        try:
            return CheckResult(url=url, status=fetch(url), files=files)
        except Exception as exc:  # ağ hatası, timeout, DNS vb.
            return CheckResult(url=url, error=type(exc).__name__, files=files)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(check, index.items()))


def summarize(results: list[CheckResult]) -> dict[str, int]:
    counts = {"OK": 0, "ENGEL": 0, "KIRIK": 0, "HATA": 0}
    for r in results:
        counts[r.state] += 1
    return counts


def format_report(results: list[CheckResult]) -> str:
    lines = []
    for r in results:
        code = str(r.status) if r.status is not None else (r.error or "-")
        lines.append(f"[{r.state:<5}] {code:<16} {r.url}  ({', '.join(r.files)})")
    c = summarize(results)
    lines.append("")
    lines.append(
        f"Toplam {len(results)} URL: {c['OK']} OK, {c['ENGEL']} ENGEL, "
        f"{c['KIRIK']} KIRIK, {c['HATA']} HATA"
    )
    if c["ENGEL"]:
        lines.append("ENGEL: site bot isteğini reddetti; linki tarayıcıda elle kontrol et.")
    return "\n".join(lines)
