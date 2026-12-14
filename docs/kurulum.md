# Kurulum ve sorun giderme

[Paketi seç ve kuruluma dön](../README.md#hangi-paketi-indirmeliyim)

## Model ayarları

Standart paketteki tercihler aşağıdadır. Bunlar her hesapta bulunmayabilir. Model yoksa OpenBot sunucunuzun sunduğu bir modeli seçin. Ajanın görev metni ve becerisi korunur.

| Ajan | Sağlayıcı | Model | Akıl yürütme |
| --- | --- | --- | --- |
| Video | codex | gpt-6.3-astra | medium |
| Kesit | antigravity | gemini-4-hydrogen | high |
| Risale Doğrulama | antigravity | gemini-4-hydrogen | high |
| Senaryo | antigravity | gemini-4-neon | high |
| Stok Video Üretme | codex | gpt-6.2-sol | max |
| Dikey Kurgu | codex | gpt-6.3-astra | high |

Tek sağlayıcılı Codex paketi Video satırını, Antigravity paketi Senaryo satırını tüm ajanlara uygular. Başka bir sağlayıcı için standart paketi kurup model seçimini OpenBot üzerinden yapın.

## İçe aktarım denetimi

| Belirti | Kontrol |
| --- | --- |
| Aktarım menüsü yok | Doğru sunucuda sahip veya yönetici olduğunuzu kontrol edin. Telefon ve sunucu sürümlerinin aktarımı desteklediğinden emin olun. |
| Dosya kabul edilmiyor | ZIP’in kökünde `openbot-transfer.json` ve `agents/` bulunmalı. Kaynak kod arşivi ya da açılmış klasör seçmeyin. |
| Altı ajan görünmüyor | Tam paketi seçtiğinizden emin olun. Önizleme uyarılarını okuyun ve eksikleri çözmeden aktarımı onaylamayın. |
| Ajan yanıt vermiyor | Bağlı model hesabının girişini, kota ve doğrulama bildirimlerini kontrol edin. Önce tek bir ajana kısa bir metin gönderin. |
| Ajanlar birbirini bulamıyor | Her ajana ayrı sohbet açın. [Teslim notunu](uygulama.md) ve ilgili ekleri aktarın. |
| Ses analiz edilemiyor | Ses okuyabilen araç veya zamanlı döküm sağlayın. Yalnızca döküm varsa duyum doğrulamasını beklemede bırakın. |
| Kaynak doğrulanamıyor | Eser, baskı ve ilgili sayfayı sağlayın. Kontrol edilmemiş satırları doğrudan alıntı olarak yayımlamayın. |
| MP4 yerine metin geldi | Ajanın çalıştığı ortamda kurgu aracı, giriş dosyaları ve çıktı yazma izni olmalı. Kurgu planını yerel editörünüzde de kullanabilirsiniz. |

## Mevcut kurulumu güncelleme

Önce kendi talimatlarınızı yedekleyin. Yeni paketi aynı isimlerle içe aktarmak kopya oluşturabilir. Yalnız talimatlar değiştiyse [ajan dizininden](../agents/) ilgili SKILL.md metnini kendi değişikliklerinizle karşılaştırın. Deneme kopyasını doğrulamadan eski ajanı veya sohbetlerini silmeyin.

Hesap parolası ve API anahtarı yalnızca kendi sağlayıcınızın bağlantı ekranında kullanılmalı. GitHub dosyalarına, proje mesajlarına veya beceri metnine eklemeyin.
