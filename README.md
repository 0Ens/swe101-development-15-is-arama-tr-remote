# swe101-development-15-is-arama-tr-remote

Junior backend iş pazarı keşif dosyası: 10 gerçek ilanın analizi, beceri boşluk analizi, başvuru takip tablosu, 2 özelleştirilmiş başvuru taslağı ve bu dosyalardaki linkleri doğrulayan, testli bir Python scripti.

## İçerik

| Dosya | Ne içerir |
|---|---|
| [ilan-analizi.md](ilan-analizi.md) | 10 ilanın analizi |
| [beceri-analizi.md](beceri-analizi.md) | Beceri sayımı, en sık 5 beceri, capstone seçimi |
| [tracker.csv](tracker.csv) | Başvuru takip tablosu |
| [basvuru-taslaklari.md](basvuru-taslaklari.md) | 2 başvuru taslağı |
| `linkcheck/` | Link kontrol scripti |
| `tests/` | pytest testleri |

## Kurulum

Python 3.13 ile denendi. Script yalnızca standart kütüphaneyi kullanır; `requirements.txt` testler için pytest kurar.

```bash
git clone https://github.com/0Ens/swe101-development-15-is-arama-tr-remote.git
cd swe101-development-15-is-arama-tr-remote
pip install -r requirements.txt
```

## Kullanım

```bash
# Klasördeki tüm .md (README hariç) ve .csv dosyalarını tara
python -m linkcheck

# Yalnızca verilen dosyaları tara
python -m linkcheck ilan-analizi.md beceri-analizi.md
```

Örnek çıktı (kısaltılmış):

```text
4 dosyada 34 benzersiz URL bulundu, kontrol ediliyor...

[OK   ] 200              https://github.com/0Ens/development-07-sql-ve-veritabani  (basvuru-taslaklari.md, beceri-analizi.md, ilan-analizi.md)
[ENGEL] 429              https://www.linkedin.com/jobs/view/4397792292/  (ilan-analizi.md)
[KIRIK] 404              https://www.linkedin.com/jobs/view/4494318871/  (ilan-analizi.md)
...
```

| Durum | Anlamı |
|---|---|
| `OK` | 2xx veya 3xx yanıt |
| `ENGEL` | 401, 403, 429 veya 999: büyük olasılıkla site bot isteğini reddetti, linki tarayıcıda elle kontrol et |
| `KIRIK` | Diğer durum kodları (ör. 404) |
| `HATA` | Yanıt alınamadı (timeout, DNS vb.) |

En az bir `KIRIK` veya `HATA` varsa çıkış kodu 1, aksi halde 0 olur. İş ilanları yayından kalkabildiği için sonuçlar zamanla değişir.

## Testler

```bash
python -m pytest -v
```

Testler gerçek ağa çıkmaz: HTTP fonksiyonu `check_urls` ve `main` fonksiyonlarına dışarıdan verilebilir (dependency injection).

Testlerin hatayı yakaladığını görmek için bir testi bilerek bozdum, `FAILED` aldım ve değişikliği geri aldım.

## Ne öğrendim

İş arama kısmı en zorlayıcı kısımlardan biriydi. Hem TR hem global pazarda uygun ilan bulmak aşırı zordu; burada sabretmeyi öğrendim. Çekirdek şartlar ve dilek listeleri çıkarttım, hangi yeteneğin ne kadar çok istendiğini gördüm ve ona göre bir capstone oluşturdum. Başvuru taslağı yazmak biraz zorladı. Genel olarak iş bulma ve başvuru sürecinin nasıl yönetilmesi gerektiğini öğrendim.
