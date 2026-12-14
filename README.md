# OpenBot Video Ekibi

Bir ders kaydını kısa bir dikey videoya dönüştürmek için **6 Türkçe ajan ve 6 beceri**. Kaydın hangi bölümünü kullanacağınıza karar verin, alıntıları kontrol edin, sahneleri planlayın ve kurguyu hazırlayın. Kendi metniniz varsa doğrudan Senaryo ile başlayabilirsiniz.

**[Kurulum ZIP’ini indir](https://github.com/ahmedsaidkilic127/openbot-video-ekibi/releases/download/v1.0.0/video-ekibi.zip)** · [Model seçenekleri](#hangi-paketi-indirmeliyim) · [Örnek sahne planı](examples/shotlist.json) · [Kurulum sorunları](docs/kurulum.md)

## Dersten dikey videoya

**[14 bölümlük animasyonu izle](https://hamidiye.site/dosyalar/video-ekibi/akis.html)** · [MP4 indir](https://raw.githubusercontent.com/ahmedsaidkilic127/openbot-video-ekibi/main/assets/akis.mp4) · [Altı ajanı tek şemada gör](assets/akis.png)

Oynatıcıda istediğiniz bölüme geçebilirsiniz. 01:12–01:48 arasındaki örnek ders kesitinin 36 saniyelik bir film için nasıl bölündüğünü izleyin. Flow, stok görüntü ve kendi klipleriniz aynı sahne için alternatif yollardır.

![Ders kaydından teslim ve revizyona kadar kaynak doğrulama, sahne seçimi, kare üretimi, kurgu ve ses denetimini gösteren 14 bölümlük animasyon](assets/akis.gif)

| Filmdeki zaman | Gösterilen işlem |
| --- | --- |
| 00:00–00:18 | Proje kaydı, kaynağa göre görev dağılımı ve kesit seçimi |
| 00:18–00:36 | Basılı kaynakla karşılaştırma, üç açılış ve sahne süreleri |
| 00:36–01:00 | Görüntü yolları, ilk ve son kare, Flow çekimi ve stok lisansı |
| 01:00–01:24 | Altyazı, konuşma, müzik, ortam sesi, teslim ve revizyon |

Animasyon örnek bir üretim kurulumunu gösterir. Görünen dış araçlar ve özel otomasyonlar ZIP’e dahil değildir. [Ajanlara gönderilecek örnek mesajları inceleyin.](docs/uygulama.md)

## Hangi paketi indirmeliyim?

Üç pakette de aynı altı ajan var. Sadece başlangıçtaki model seçimleri değişiyor. **Tek paket indirin.** Hesabınızda ilgili model yoksa içe aktardıktan sonra erişebildiğiniz bir modeli seçin.

| OpenBot kurulumunuz | İndireceğiniz dosya |
| --- | --- |
| Codex ve Antigravity kullanıyorum veya emin değilim | [Standart paket](https://github.com/ahmedsaidkilic127/openbot-video-ekibi/releases/download/v1.0.0/video-ekibi.zip) |
| Tüm ajanları Codex ile başlatacağım | [Codex paketi](https://github.com/ahmedsaidkilic127/openbot-video-ekibi/releases/download/v1.0.0/video-ekibi-codex.zip) |
| Tüm ajanları Antigravity ile başlatacağım | [Antigravity paketi](https://github.com/ahmedsaidkilic127/openbot-video-ekibi/releases/download/v1.0.0/video-ekibi-antigravity.zip) |

> GitHub’ın **Code → Download ZIP** düğmesi kaynak kodunun tamamını indirir. OpenBot için yukarıdaki paketlerden birini açmadan kullanın.

## Telefondan kurulum

1. OpenBot’ta kendi sunucunuzu sahip veya yönetici hesabıyla açın. En az bir model hesabınız bağlı olsun.
2. **Sunucu ayarları → Aktarım → Bu sunucuya içe aktar → Dosya seç** yolunu izleyin.
3. İndirdiğiniz ZIP’i seçin. Önizlemede altı ajanı ve her birinde bir beceriyi kontrol edin. İhtiyacınız olanları işaretleyin. Aynı isimli ajanları yeniden aktarmak ikinci bir kopya oluşturabilir.
4. Aktarımı onaylayın. Her ajan için **Model** ekranında bağlı hesabınızı ve kullanacağınız modeli kontrol edin. İlk deneme için **Video** yeterli.

Kurulumda terminal veya Python gerekmez. Paket hesap, API anahtarı, kitap arşivi, özel sohbet, zamanlanmış iş ya da medya aracı içermez. **MP4 teslimi** için ajanın görüntü ve ses dosyalarına ve çalışan bir kurgu aracına erişmesi gerekir.

## İlk deneme

Aşağıdaki metni **Video** ajanına gönderin. Kaynak dosyası yüklemeden iş akışını deneyebilirsiniz. Model kullanımınız hesabınızın tarifesine tabidir.

> Sadece metinle deneme yap. Araç kullanma, başka ajan çağırma ve dosya yükleme. Aşağıdaki özgün metin için 12 saniyelik, 9:16 oranında üç sahne öner. Her sahnenin başlangıcını, bitişini, ekrandaki yazıyı ve kadrajını ver. Eksik malzemeleri say ve üretime geçmeden onayımı bekle.
>
> Bir avuç toprağa bir tohum bıraktım. Her sabah aynı saksıya baktım. Bir sabah, iki küçük yaprak vardı.

**Beklenen sonuç** üç sahnelik bir taslak ve eksik malzeme listesi. Örneğin ilk dört saniyede avuç içindeki tohumu, sonraki bölümde saksıyı, son karede filizi görebilirsiniz. [Örnek JSON](examples/shotlist.json) ve [zamanlı altyazı](examples/tohum.srt) ile karşılaştırın.

## Hangi ajana ne göndereceğim?

| Ajan ve talimatı | Sizden gereken | Beklenen teslim |
| --- | --- | --- |
| [Video](agents/video/skills/video-ekibi-video/SKILL.md) | Kaynak, hedef süre ve onay sınırı | Proje planı, görev dağılımı, son kontrol |
| [Kesit](agents/kesit/skills/video-ekibi-kesit/SKILL.md) | Ders kaydı, varsa döküm | Seçilen aralık, kesilmiş ses ve zamanlı metin |
| [Risale Doğrulama](agents/risale/skills/video-ekibi-risale/SKILL.md) | Kesit ve karşılaştırılacak baskı | Kaynak listesi, doğrulanan ve belirsiz ifadeler |
| [Senaryo](agents/senaryo/skills/video-ekibi-senaryo/SKILL.md) | Doğrulanmış satırlar veya özgün metin | Açılış, sahne listesi ve ses planı |
| [Stok Video Üretme](agents/stok/skills/video-ekibi-stok/SKILL.md) | Sahne planı ve kullanım koşulları | Çekim seçenekleri, lisans kayıtları ve kurguya teslim |
| [Dikey Kurgu](agents/kurgu/skills/video-ekibi-kurgu/SKILL.md) | Klipler, ses ve onaylı metin | Araç varsa MP4 ve SRT, yoksa kurgu planı |

**Ders kaydıyla** Video → Kesit → Risale Doğrulama → Senaryo → gerekiyorsa Stok Video Üretme → Dikey Kurgu sırasını izleyin. **Kendi çekimlerinizle** Senaryo → Dikey Kurgu yeterli olabilir. Ajanlar arası iletişim yoksa önceki ajanın teslim notunu ve dosyalarını sıradakine iletin.

[Altı ajan için hazır mesajlar ve teslim örneği](docs/uygulama.md) · [Kendi sisteminize uyarlama ve Python komutları](docs/entegrasyon.md)

## Depoda ne var?

| Yol | İşlevi |
| --- | --- |
| [video-ekibi.zip](video-ekibi.zip) | Ana daldaki standart OpenBot paketi |
| [openbot-transfer.json](openbot-transfer.json) | Ajan profilleri, model tercihleri ve beceri yolları |
| [agents/](agents/) | Her rolün düzenlenebilir SKILL.md talimatları |
| [examples/](examples/) | Doldurulmuş örnekler, sahne listesi ve SRT |
| [tools/](tools/) ve [tests/](tests/) | Paket oluşturma, altyazı dönüştürme ve testler |
| [index.html](index.html) | Standart ZIP ile aynı klasörde açılabilen tanıtım sayfası |

Bağımsız topluluk çalışması. Paketler OpenBot **0.88.0** aktarım ve beceri doğrulayıcılarıyla kontrol edildi. Farklı bir telefonda uçtan uca üretim testi yapılmadı.
