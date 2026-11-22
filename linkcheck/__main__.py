"""Kullanım: python -m linkcheck [dosya ...]

Dosya verilmezse çalışılan klasördeki README dışındaki tüm .md ve .csv
dosyaları taranır. KIRIK veya HATA varsa çıkış kodu 1 olur.
"""

import argparse
import sys
from pathlib import Path

from linkcheck.report import Fetch, check_urls, default_fetch, format_report, index_urls, summarize


def default_files() -> list[Path]:
    files = sorted(Path(".").glob("*.md")) + sorted(Path(".").glob("*.csv"))
    return [p for p in files if p.name.lower() != "readme.md"]


def main(argv: list[str] | None = None, fetch: Fetch = default_fetch) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m linkcheck",
        description="Markdown/CSV dosyalarındaki URL'lerin HTTP durumunu kontrol eder.",
    )
    parser.add_argument("files", nargs="*", type=Path, help="taranacak dosyalar")
    args = parser.parse_args(argv)

    # Windows'ta çıktı pipe'a/dosyaya gidince varsayılan kodlama cp1252 olur
    # ve rapordaki Türkçe karakterler (ğ, ı, ş) yazılamaz; UTF-8'e zorla.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    files = args.files or default_files()
    if not files:
        print("Taranacak dosya bulunamadı.")
        return 0

    docs = {str(p): p.read_text(encoding="utf-8") for p in files}
    index = index_urls(docs)
    print(f"{len(files)} dosyada {len(index)} benzersiz URL bulundu, kontrol ediliyor...\n")

    results = check_urls(index, fetch=fetch)
    print(format_report(results))

    counts = summarize(results)
    return 1 if counts["KIRIK"] or counts["HATA"] else 0


if __name__ == "__main__":
    sys.exit(main())
