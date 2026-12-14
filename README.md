# OpenBot Video Ekibi

Risale derslerinden kısa dikey videolar hazırlamak için Türkçe görev talimatları ve altı OpenBot becerisi.

[Kurulum paketini indir](https://hamidiye.site/dosyalar/video-ekibi/video-ekibi.zip) · [Örnek istekleri incele](https://hamidiye.site/dosyalar/video-ekibi/)

## Kurulum

1. Bu depodaki `video-ekibi.zip` dosyasını açmadan kaydedin. GitHub’ın **Code → Download ZIP** seçeneği tüm depoyu indirir ve bu arşiv OpenBot'a doğrudan aktarılamaz.
2. Kendi OpenBot sunucunuzda sahip veya yönetici olarak **Sunucu ayarları → Aktarım → Bu sunucuya içe aktar** seçeneğini açın.
3. Paketi seçin. Önizlemede istediğiniz ajanları işaretleyin. Aynı adla kurulu ajanlar varsa ikinci bir kopya oluşabilir.
4. Ajanlara erişebildiğiniz modelleri atayın. Kaynak kaydınızı Video ajanına ekleyin.

> Bu dersten 40 saniyelik bir dikey video planla. Önce seçtiğin kesiti ve ana fikri göster. Onayımı almadan ücretli üretime başlama.

## Ekip

| Ajan | Sorumluluk |
| --- | --- |
| [Video](agents/video/skills/video-ekibi-video/SKILL.md) | Yapımı ve teslimi yönetir. |
| [Kesit](agents/kesit/skills/video-ekibi-kesit/SKILL.md) | Bağımsız bir bölüm seçer ve zamanlı döküm hazırlar. |
| [Risale Doğrulama](agents/risale/skills/video-ekibi-risale/SKILL.md) | Duyulan sözle kaynak metni karşılaştırır. |
| [Senaryo](agents/senaryo/skills/video-ekibi-senaryo/SKILL.md) | Açılış, sahne ve ses planını oluşturur. |
| [Stok Video Üretme](agents/stok/skills/video-ekibi-stok/SKILL.md) | Görüntüleri ve kullanım lisanslarını inceler. |
| [Dikey Kurgu](agents/kurgu/skills/video-ekibi-kurgu/SKILL.md) | Dikey kurgu, altyazı ve ses tasarımını üstlenir. |

Kendi kaynaklarınızı, model hesaplarınızı ve medya araçlarınızı bağlayın. Ajanlar birbirlerine erişemiyorsa teslim notlarını sıradaki ajana iletin. Paket özel otomasyon, hesap, sohbet geçmişi, kitap veya medya içermez.

## Paketi yeniden oluşturma

Ajan profilleri `openbot-transfer.json` içinde, beceriler `agents/` altında bulunur. Depo kökünde aşağıdaki komutu çalıştırın.

```sh
git archive --format=zip --output=video-ekibi.zip HEAD openbot-transfer.json agents
```

Komut son kaydedilmiş Git sürümünü kullanır. İlk paketin altı profili ve altı becerisi OpenBot 0.88.0 doğrulama koduyla kontrol edildi. Ayrı bir cihazda uçtan uca kurulum denenmedi.
