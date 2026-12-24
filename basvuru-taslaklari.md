# Başvuru Taslakları

<!--
Kurallar:
- 150-250 kelime.
- İlandaki en az 2 somut gereksinime kendi projenden URL'li kanıtla karşılık ver.
- Jenerik cümle yok: her cümle ya ilana ya kanıta bağlı olacak.
- İlk taslağı sen yaz; Claude Code sonra editörlük yapacak.
-->

## Taslak 1 — TR ilanı (Türkçe)

- **İlan:** (ilan-analizi.md → İlan 1 — Insider One (Junior Backend Engineer))
- **Hedeflenen gereksinimler:**
  1.  Have built at least one end to end backend project (API, databases, and tests)
  2.  Have a basic understanding of SQL, Git, and Docker

Merhaba Insider One ekibi,

Junior Backend Engineer ilanınızla ilgileniyorum. İlanın istediği gereksinimlerden ikisini projelerimle karşılıyorum.

Birincisi, uçtan uca bir backend projesi. Express ile yazdığım bu projede kimlik doğrulama endpoint'leri, SQLite (better-sqlite3) veritabanı ve auth akışı için yazılmış testler var. Testlerde başarılı kayıt ve girişin yanında hatalı istekler, yetkisiz erişim ve başka kullanıcının notuna erişim gibi ters durum senaryoları da kontrol ediliyor. Oturum açmada JWT kullanılıyor; başka bir kullanıcının notuna erişilmek istendiğinde, notun varlığını sızdırmamak için API 404 dönüyor: https://github.com/0Ens/development-08-auth-ve-guvenlik-temelleri

İkincisi, SQL, Git ve Docker. Ziyaretçi defteri projemde mesajların tutulduğu veritabanını SQLite dosyasından Turso'ya taşıdım; better-sqlite3 yerine @libsql/client'a geçtim ve veritabanı çağrılarını async/await'e çevirdim: https://github.com/0Ens/development-10-deployment-ve-docker

Git'te değişikliklerimi add, commit ve push ile GitHub'a gönderdim. Projedeki CI, her push'ta API testlerini (npm ci, npm test) çalıştırıyor: https://github.com/0Ens/development-10-deployment-ve-docker/blob/main/.github/workflows/ci.yml

Sunucu için yazdığım Dockerfile FROM, WORKDIR, COPY, RUN, ENV, USER, EXPOSE, CMD adımlarıyla uygulamayı paketliyor: https://github.com/0Ens/development-10-deployment-ve-docker/blob/main/server/Dockerfile

MEDULA'daki 20 iş günlük zorunlu stajımda programlama temelleri, veri yapıları ve algoritma eğitimi aldım; sonrasında mentör programına devam ederek REST API, SQL ve JWT ile projeler geliştirdim. İngilizce teknik dokümantasyonu okuyup toplantılara katılabiliyorum.

Teşekkür ederim.

Enes Erul

---

## Taslak 2 — Remote ilan (English)

- **Job posting:** (ilan-analizi.md → İlan 4 — Sezzle (Junior Software Engineer with Accounting Experience))
- **Targeted requirements:**
  1. Experience with backend API development
  2. Experience with relational database storage and retrieval

Dear Sezzle team,

I am applying for the Junior Software Engineer role. To be clear from the start: I have no accounting or financial analyst experience, and I have not graduated yet. I can show project work for two of your technical requirements.

For backend API development, I built a notes API with Node.js and Express that has user registration, JWT login and per-user note ownership. When someone requests another user's note, it returns 404 so the note's existence is not revealed: https://github.com/0Ens/development-08-auth-ve-guvenlik-temelleri

For relational database storage and retrieval, I moved an in-memory notes API to SQLite. It has related notes and categories tables, parameterized queries and a LEFT JOIN that keeps uncategorized notes in the results. Tests run against an in-memory database: https://github.com/0Ens/development-07-sql-ve-veritabani

You also ask for experience with LLM tools. I use Claude Code in my projects. In my deployment project, it wrote some of the tests and functions, I wrote most of the remaining tests using those as examples, and I did a general review of its work: https://github.com/0Ens/development-10-deployment-ve-docker

Thank you for your time.

Best regards,
Enes Erul
