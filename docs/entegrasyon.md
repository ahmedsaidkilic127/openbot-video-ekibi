# Yerel sisteme entegrasyon

[OpenBot’a hazır ZIP ile kurulum](../README.md) için bu bölüm gerekmez. Buradaki araçlar Python 3.10 veya üstüyle çalışır. Ek paket, sunucu erişimi ve API anahtarı gerektirmez. Windows’ta `python3` yerine `py -3` kullanabilirsiniz.

## 1. Kaynağı alın ve denetleyin

```sh
git clone https://github.com/ahmedsaidkilic127/openbot-video-ekibi.git
cd openbot-video-ekibi
python3 tools/package.py --check
python3 -m unittest discover -s tests -v
```

İlk komutun oluşturduğu klasörde çalışın. ZIP denetimi standart paketi kaynaklardan tekrar üretip her baytı karşılaştırır.

## 2. Kendi ajan grubunuzu seçin

Sadece senaryo ve kurgu istiyorsanız aşağıdaki tek komutu çalıştırın.

```sh
python3 tools/package.py --only senaryo kurgu --profile video --output dist/iki-ajan.zip
```

`dist/iki-ajan.zip` dosyasını OpenBot’un Aktarım ekranından seçin. Önizlemede iki ajan olmalı. `--profile video` yalnızca Video ajanının sağlayıcı, model ve akıl yürütme ayarlarını kopyalar. Video ajanını pakete eklemez.

| Seçenek | Değer |
| --- | --- |
| `--only` | Boşlukla ayrılmış `video kesit risale senaryo stok kurgu` adlarından istedikleriniz. Verilmezse altısı da eklenir. |
| `--profile` | Aynı listedeki bir ajanın model ayarları. Verilmezse her ajan kendi ayarını korur. |
| `--output` | Özel paketin hedefi. Varsayılan özel çıktı `dist/ekibim.zip`. |
| `--check` | Aynı parametrelerle oluşturulmuş ZIP’i yazmadan doğrular. |

Hazır paketleri yeniden üretmek için depo kökünde çalıştırın.

```sh
python3 tools/package.py
python3 tools/package.py --profile video --output dist/video-ekibi-codex.zip
python3 tools/package.py --profile senaryo --output dist/video-ekibi-antigravity.zip
```

## 3. Sahne listesini kurguya taşıyın

```sh
python3 tools/subtitles.py examples/shotlist.json work/tohum.srt
```

Çıktıyı kurgu programınızın altyazı kanalına aktarın. [Beklenen SRT](../examples/tohum.srt) üç bölüm içerir. İkinci bölüm 4. saniyede başlar ve 8,5. saniyede biter.

Kendi [sahne listenizi](../examples/shotlist.json) `work/shotlist.json` olarak kaydedin. `duration_sec` hedef süredir. `scenes` içindeki her sahne için 1’den başlayan sıralı `id`, film başından itibaren saniye olarak `start_sec` ve `end_sec`, ayrıca `text` zorunludur. `visual` kadraj notudur. Dönüştürücü bitişik zamanları milisaniyeye yuvarlar. Boşluk veya çakışma varsa hata verir. Her sahne tek bir altyazı oluşturur.

```sh
python3 tools/subtitles.py work/shotlist.json work/film.srt
```

Aynı çıktı adı tekrar kullanılırsa dosya yenilenir. Araç sesi dinlemez. Tahmini süreleri son ses kaydına göre düzeltin.

## 4. Görevleri uyarlayın

1. Örneğin kurumunuza uygun altyazı stili için [Dikey Kurgu becerisini](../agents/kurgu/skills/video-ekibi-kurgu/SKILL.md) değiştirin. Dosyanın başındaki `name` değerini ve klasör adını koruyun.
2. [Profil dosyasındaki](../openbot-transfer.json) aynı ajanın `description` alanını da güncelleyin. İki metin birbirine ters düşmemeli. Model tercihini değiştirecekseniz kendi kurulumunuzda bulunan sağlayıcı, model kimliği ve desteklenen akıl yürütme düzeyini kullanın.
3. `python3 tools/package.py` ile paketi oluşturun ve testleri tekrarlayın. Özel dosyalarınızı `work/` içinde tutun. Paketleyici yalnızca aktarım tanımını ve seçilen beceri dosyalarını alır. Talimatlara yazılan bilgiler paylaşılır.
4. OpenBot dışındaki bir sisteme uyarlarken her SKILL.md dosyasının görev metnini ilgili rolün talimat alanına aktarın. Model ve dosya erişimini o sistemde ayrıca tanımlayın. ZIP, OpenBot aktarım biçimindedir.

[Hazır görev örnekleri](uygulama.md) · [Sorun giderme](kurulum.md)
