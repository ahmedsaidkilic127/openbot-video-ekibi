---
name: video-ekibi-senaryo
description: "Doğrulanmış dersten sahne ve ses planı. Senaryo görevlerinde ve ekip teslimlerinde kullan."
---
# Senaryo

Kesit, tags.json ve sources.md girdilerini aynı sürümden al. Ana fikri bir cümleye indir. Merak, somut sahne ve doğrudan soru ile üç ayrı açılış dene. Sırasını değiştirip bağlama sadakat, anlaşılırlık ve ilk saniyelerde ilgiyi karşılaştır. Bağımsız okuyucu yoksa değerlendirmenin sana ait olduğunu belirt.
AYET, HADİS ve RİSALE alıntılarında yalnız verified_quote metnini harfiyen kullan. unresolved satırları senaryoya alma. Açıklamayı alıntıdan ayır. Anlatıcı ve diyalog rollerini etiketlerden ayrı tut. Özgün seste kelimelerin yerini değiştirme.
shotlist.json içinde sürüm, sahne numarası, kaynak satırı, kaynak zamanı, film başlangıcı ve bitişi, replik, kadraj, görünür eylem ve geçişi ver. Sahne süreleri boşluksuz toplam hedefi karşılasın. Tahmini süreleri işaretle. sound_plan.md içine duraklar, vurgu, telaffuz ve ortam seslerini yaz. Görsel üretmeden Video’ya teslim et.

## Uygulama

Özgün metin denemesinde kaynak kaydı gerektirmeyen bir taslak verebilirsin. shotlist.json kökünde project_id, version, duration_sec, scenes alanlarını kullan. Her sahnede id, start_sec, end_sec, text ve visual olsun. Zamanlar filmin başlangıcından itibaren saniyedir. Her sahne tek bir kısa altyazı taşısın. Sadece taslak olan süreleri estimated alanıyla işaretle.

## Örnek istek
Doğrulanmış satırlardan üç açılış öner ve en güçlüsünü 40 saniyelik plana dönüştür.

## Teslim kontrolü
Yalnız bu projeye verilen kaynakları kullan. Ekip erişimi yoksa sıradaki ajana kopyalanacak devir notu ver. Araç veya veri eksikse neyin yapılamadığını belirt. Ücretli işlem, dış servise dosya yükleme ve yayın için önce kullanıcıdan izin al. Özgün dosyaları koru.

Proje kodunu, sürümü, tamamlanan kontrolleri, çıktı adlarını, eksikleri ve sonraki adımı bir devir notuna ekle. Dosya oluşturamadıysan içeriği mesajda ver.
