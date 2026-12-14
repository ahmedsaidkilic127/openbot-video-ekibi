# İlk projeyi yürütme

[Tohum örneği](../examples/project.json) bir metin denemesidir. İçinde kayıt veya lisanslı çekim yoktur. Proje dosyasındaki izinler çalışma talimatıdır. Gerçek araç izinlerini ayrıca OpenBot üzerinden yönetin.

## Ders kaydıyla çalışmak

Aşağıdaki mesajlarda örnek proje kodu **ders-01**. Aynı projede aynı kodu kullanın. Kayıt değişirse sürümü artırın ve alıntıları tekrar kontrol edin.

### 1. Video

> ders-01, sürüm 1. Ekli dersten 30–40 saniyelik, 9:16 oranında bir video planla. Özgün sesi koru. Önce ana fikri ve kesit önerisini göster. Harici servise yükleme, ücretli işlem ve yayın için ayrı onay iste.

Proje kaydını ve sürenin belirlendiği görev notunu Kesit’e gönderin.

### 2. Kesit

> ders-01 için ekli kayıttan tek başına anlaşılabilen kesintisiz bir bölüm seç. Başını ve sonunu dinle. Özgün kayıttaki zaman aralığını ve kesit içi dökümü ayrı göster. Emin olmadığın sözcükleri işaretle.

Beklenen dosyalar `SECIM.json`, `kesit.mp3` ve `kesit_transkript.json`. Kırpılmış hece varsa aralığı düzeltin.

### 3. Risale Doğrulama

> ders-01 kesitini ve dökümü eklediğim baskıyla karşılaştır. Duyulan sözü, matbu metni ve açıklamayı ayır. Eşleştiremediğin satırları ve eksik kaynakları belirt.

`tags.json` ve `sources.md` içindeki belirsiz alıntıları ayırın. Sadece doğrulanan satırlarla devam edin.

### 4. Senaryo

> ders-01 için doğrulanmış ifadeleri değiştirmeden üç açılış öner. Seçilen açılışla özgün sese uygun bir shotlist.json ve sound_plan.md hazırla. Süreleri saniye olarak yaz ve her sahneye tek kısa altyazı koy.

Özgün metinle çalışıyorsanız ilk üç adımı atlayabilirsiniz. [Sahne örneğini](../examples/shotlist.json) biçim olarak kullanın.

### 5. Stok Video Üretme

> Her sahne için 9:16 kırpmaya uygun çekim öner. Kullanım koşullarını, klip kimliğini, üreticiyi ve kaynak adresini kaydet. Onay almadan satın alma veya indirme yapma. Bulamadığın çekimi eksik olarak işaretle.

`HANDOFF.json` ile birlikte gerçekten erişilebilen dosyaları da iletin. Kendi klipleriniz varsa bu adımı atlayın.

### 6. Dikey Kurgu

> Onaylı ses, sahne listesi ve ekli kliplerden 1080×1920 bir taslak hazırla. Önce tek altyazı örneği göster. Onaydan sonra MP4 ve SRT üret. İlk ve son kareleri, ses eşleşmesini ve toplam süreyi kontrol et. Yayımlama.

## Elle devir örneği

Ajanlar ortak dosya alanı kullanmıyorsa bu mesajı dosyalarla birlikte Dikey Kurgu’ya gönderin.

> **tohum-01 · sürüm 1 · Senaryo → Dikey Kurgu**
> Ekler project.json, shotlist.json ve tohum.srt. Üç sahne 0–12 saniyeyi kapsıyor. Zamanlar tahmini. Ses yok. Çekimler henüz gelmedi. Şimdilik yalnız altyazı ve kadraj planını kontrol et. Dosya yükleme, satın alma ve yayın izni yok.

[Kuruluma dön](../README.md)
