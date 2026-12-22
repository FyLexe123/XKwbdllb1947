# Kablosuz Teknoloji Nasıl Çalışır? — 60 saniyelik açıklayıcı video

## Amaç
Kafa Yattıkça için Türkçe, dinamik ve anlaşılır, belgesel tadında 60 saniyelik teknoloji videosu.

## Görsel dil
- 1920×1080, 30 FPS, 60 saniye.
- Koyu lacivert arka plan, ince teknik grid, camgöbeği/mavi sinyal vurguları.
- Cihaz silüetleri, anten ve radyo dalgası diyagramları, dijital bit animasyonları.
- Temiz, yüksek kontrastlı Türkçe metinler; her sahnede tek ana fikir.
- Givemotion timeline ile sahne geçişleri ve hareketli sinyal grafikleri.

## Anlatım
Türkçe erkek anlatıcı (tr-TR-AhmetNeural), Edge TTS ile render sırasında otomatik oluşturulur. Metin: video/narration.txt.

## Sahne akışı
0–6 sn giriş; 6–14 sn dijital bitler; 14–22 sn sinyal kodlama; 22–31 sn radyo dalgaları; 31–40 sn alıcı ve çözümleme; 40–48 sn sinyal zayıflaması; 48–55 sn Wi-Fi/Bluetooth/5G; 55–60 sn sonuç.

## Render
GitHub Actions → Render Video → Run workflow. Varsayılan ayarlar yüksek kalite, 30 FPS. Çıktı MP4 ve önizleme dosyaları artifact olarak yüklenir.
