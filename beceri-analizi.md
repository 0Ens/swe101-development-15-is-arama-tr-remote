# Beceri Boşluk Analizi

Kaynak: `ilan-analizi.md` içindeki 10 ilan.

## Sayım yöntemi

- Her beceri bir ilanda kaç kez geçerse geçsin **1** sayıldı.
- Çekirdek ve dilek ayrı sayıldı. Bir beceri hem çekirdekte hem dilekte geçiyorsa her iki sütuna da yazıldı, ama "İlan sayısı" sütununda bir kez sayıldı. Bu yüzden bazı satırlarda Çekirdek + Dilek toplamı İlan sayısından büyük olabilir. Docker satırında bu durum var: İlan 1 hem çekirdekte hem dilekte Docker geçiyor.
- Sadece **ilanın kendi cümlesi** sayıldı. Karşılama, Zayıf ve kendi notlarım sayıma girmedi.
- "Örnek" listelerde geçen diller (ör. "such as Java, JavaScript, or C#", "e.g. Python, Java, Go") ve "veya" ile verilen seçenekler (ör. "Go or Python") sayıldı.
- Kelime farklılıkları: "MySQL" ve "PostgreSQL" SQL'e, "API development" API'ye sayıldı. "REST" kelimesi hiçbir ilanda geçmediği için beceri "API" olarak adlandırıldı.
- Tek kelime ile sayılan beceriler: "tests" ve "testable" test başlığına sayıldı.
- Sayımlar `ilan-analizi.md` içindeki 10 ilanın metninden kontrol edildi.

## Tüm beceriler (ham sayım)

| Beceri | İlan sayısı (/10) | Çekirdek | Dilek |
|---|---|---|---|
| Java | 4 | 4 | 0 |
| Spring Boot | 2 | 2 | 0 |
| Python | 4 | 4 | 0 |
| Go | 3 | 3 | 0 |
| Docker | 4 | 2 | 3 |
| SQL | 5 | 4 | 1 |
| Git | 2 | 2 | 0 |
| NoSQL | 3 | 2 | 1 |
| API (REST kelimesi ilanlarda geçmiyor) | 4 | 3 | 1 |
| Test | 3 | 3 | 0 |
| CI/CD | 2 | 1 | 1 |
| AWS | 3 | 2 | 1 |

## En sık 5 beceri

| # | Beceri | Sayı (/10) | Durum | Kanıt (path kartı / repo URL) |
|---|---|---|---|---|
| 1 | SQL | 5 | ✅ karşılandı | https://github.com/0Ens/development-07-sql-ve-veritabani (repository katmanlı API, SQLite) |
| 2 | API (REST) | 4 | ✅ karşılandı | https://github.com/0Ens/development-08-auth-ve-guvenlik-temelleri (Express API) |
| 3 | Docker | 4 | kısmen | https://github.com/0Ens/development-10-deployment-ve-docker/blob/main/server/Dockerfile (Dockerfile yolu doğrulandı) |
| 4 | Java | 4 | kısmen | https://github.com/0Ens/origami-guide/blob/main/backend/pom.xml (kişisel proje, ekip deneyimi yok) |
| 5 | Python | 4 | ❌ eksik | https://github.com/0Ens/swe101-02-veri-ve-ai (veri projesi, backend değil) |

## Capstone seçimi

Capstone adayım, SQL veritabanı kullanan bir Python REST API'si. Ödevde topladığım 10 ilanda sık istenen gereksinimler SQL (5/10) ve Python (4/10) oldu; bu yüzden iki beceriyi de içeren bir proje yapmak istedim. Python bilgim var ama bu dilde bir backend projesi yapmadım; bu projeyle Python backend deneyimsizliğimi kapatacağım. SQL'de zaten bir temelim var (development-07), bu projede kapsamımı genişleteceğim. En büyük riskim Python backend deneyimsizliğim; bu yüzden kapsamı küçük tutup önce tek bir endpoint ve veritabanı şemasıyla başlamayı planlıyorum.