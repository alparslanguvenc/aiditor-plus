# AI-ditor Plus

<img src="static/brand.svg" alt="AI-ditor Plus A+ logosu" width="112" height="112">

**Her dergi için kendi düzeni, kaldığınız yerden devam eden bir çalışma alanı.**

AI-ditor Plus, akademik dergi editörlerinin mizanpaj işlerini kolaylaştırmak için **kâr amacı güdülmeden** geliştirilmiş, **MIT lisanslı açık kaynak** bir masaüstü uygulamasıdır. Bir dergi hesabı oluşturun, örnek sayfa düzenlerinden birini seçin, derginizin kimliğini tanımlayın ve makalelerinizi aynı ön ayarlarla hazırlayın.

Geliştirici: **Alparslan Güvenç** · [MIT lisansı](LICENSE) · [Sürüm notları](CHANGELOG.md)

📘 **[Kullanım Kılavuzu](docs/KULLANIM_KILAVUZU.md)** — kurulumdan Word/PDF çıktısına kadar her adımın ekran görüntülü anlatımı.

## İndirme

- [macOS kurulumu — Apple Silicon (M1–M4)](https://github.com/alparslanguvenc/aiditor-plus/releases/latest/download/AIditorPlus_Installer.dmg)
- [macOS kurulumu — Intel işlemcili Mac](https://github.com/alparslanguvenc/aiditor-plus/releases/latest/download/AIditorPlus_Installer_Intel.dmg)
- [Windows kurulumu](https://github.com/alparslanguvenc/aiditor-plus/releases/latest/download/AIditorPlus_Setup.exe)
- [Tüm sürümler ve dosya doğrulama özetleri](https://github.com/alparslanguvenc/aiditor-plus/releases)

macOS 13 veya üzerinde Mac'inize uygun DMG'yi açıp (Elma menüsü → Bu Mac Hakkında: “Apple M…” ise Apple Silicon, “Intel” ise Intel dosyası) **AI-ditor Plus** uygulamasını **Applications** klasörüne sürükleyin. Windows'ta kurulum dosyasını çalıştırın. Uygulama kendi Python ortamını içerir; kaynak koddan çalıştırmıyorsanız Python kurulumu gerekmez. Windows masaüstü penceresi Microsoft Edge WebView2 kullanır.

**macOS'ta ilk açılış:** Uygulama Apple noter onayına sahip olmadığından macOS ilk açılışı engeller. macOS 15 ve sonrasında **Sistem Ayarları → Gizlilik ve Güvenlik → Yine de Aç**, macOS 13–14'te uygulamaya **Control+tıklayıp → Aç** yolunu izleyin; bu yalnızca bir kez gerekir. Ayrıntılı adımlar kurulum diskindeki *İlk Açılış – Okuyun* dosyasında ve [kullanım kılavuzunda](docs/KULLANIM_KILAVUZU.md#2-kurulum) yer alır. Uygulama yine açılmazsa hatayı bir uyarıyla bildirir ve ayrıntıları `~/Library/Logs/AI-ditor Plus/aiditor-plus.log` dosyasına yazar.

## 2.4.5 düzeltmesi

- **Formüller:** Word'deki üst/alt simgeler (σ², Rₜ) ve denklem düzenleyicisiyle yazılmış formüller içe aktarımda kayboluyor ya da düz metne dönüşüyordu. Artık korunuyor ve PDF ile Word çıktısında üst/alt simge olarak yazılıyor; Yunan harfleri ve matematik sembolleri PDF'te matematik yazı tipiyle basılıyor.
- **Word'de tek sayfalık kapak:** İki dilli kutulu kapak Word çıktısında *Sıkı/Çok sıkı* yerleşimi uygulamadığı için uzun özetlerde ikinci sayfaya taşıyordu; artık yazı ve boşluklar küçülüyor.
- **Makale dili:** Kapak bilgilerine *Makale dili* seçimi eklendi. İngilizce makalelerde İngilizce başlık ana başlık olur; Word içe aktarımı dili metinden belirler. Başlık alanlarının etiketleri hangisinin ana başlık olduğunu gösterir.
- **PDF'te yazı tipi:** PDF'i Acrobat'ta düzeltirken aynı yazı tipini kullanmak için ücretsiz TeX Gyre yazı tiplerini kurmanız gerekir; ayrıntılar kılavuzun SSS bölümünde.

## 2.4.4 düzeltmesi

- **Türkçe tablo ve şekil etiketleri:** Türkçe makalelerin PDF (LaTeX) çıktısında başlıklar “Table 1.” / “Figure 1.” yerine “Tablo 1.” / “Şekil 1.” olarak yazılır. “Yalnızca İngilizce” modunda Table/Figure kullanılır. Word çıktısı zaten Türkçe etiket kullanıyordu.
- **Word resim yazıları:** Word'ün *Başvurular → Resim Yazısı Ekle* ile eklenen başlıklar tanınmaya devam eder; bölüm numaralı başlıklar (“Tablo 2.1”) ve *Çizelge, Resim, Görsel, Grafik* etiketleri de artık tanınır.

## 2.4.3 düzeltmesi

- **DOI Word'den alınır ve atıfta görünür:** Makale Word dosyasının baş kısmında veya üst/alt bilgisinde “DOI: 10…” ya da doi.org bağlantısı varsa DOI alanı içe aktarımda doldurulur ve önerilen atıfın sonuna eklenir. DOI girilmemişse çıktı panelinde uyarı gösterilir. Önerilen atıfta dergi adından sonra APA'daki virgül eklendi; boş cilt/sayı alanları atıfta “x” olarak görünmez.
- **Satır sonunda kelime bölme:** **Dergi tasarımı ve ayarları → Yerleşim ve tipografi** bölümünden kapatılabilir; kelimeler PDF'te tireyle bölünmeden alt satıra geçer.
- **Sorumlu yazar bilgisi:** **Dipnot ve lisans** bölümünden ilk sayfadaki sorumlu yazar satırı “yalnızca ad ve e-posta” olarak ayarlanabilir.

## 2.4.2 düzeltmesi

- **Zotero, Mendeley ve EndNote atıfları:** Bu programların Word'e alan veya içerik denetimi olarak eklediği metin içi atıflar içe aktarımda kayboluyordu. Artık metne olduğu gibi aktarılıyor ve Word/PDF çıktısında kaynakçaya bağlanıyor. Eski sürümle aktarılmış makaleler için Word dosyasını yeniden içe aktarın.
- **Önerilen atıf:** Atıfın sonuna makalenin DOI bağlantısı eklenir. Atıfta derginin Türkçe adı (varsayılan) veya İngilizce adı kullanılabilir: **Dergi tasarımı ve ayarları → Dipnot ve lisans → Atıfta dergi adı**.

## 2.4.1 düzeltmesi

macOS kurulumu iyileştirildi: Intel işlemcili Mac'ler için ayrı kurulum dosyası eklendi, başlatma hataları artık sessizce kapanmak yerine bir uyarı ve kayıt dosyasıyla bildiriliyor, masaüstü penceresi açılamazsa uygulama tarayıcıda açılıyor ve kurulum diskine ilk açılış rehberi eklendi.

## 2.4 ile gelenler

Bu sürümdeki yenilikler, uygulamayı kullanan editörlerin geri bildirimleriyle şekillendi. Yeni seçeneklerin varsayılanları mevcut şablon görünümünü değiştirmez.

- **Otomatik sayfa aralığı:** *Bitiş Sayfası* boş bırakıldığında makalenin son sayfası mizanpaj tamamlandıktan sonra hesaplanır. Künye, önerilen atıf ve üst bilgilerdeki sayfa aralığı tek işlemde doğru çıkar; mizanpajı iki kez oluşturmak gerekmez.
- **Kısa başlık:** Üst bilgilerde kullanılacak kısa başlık artık kapak bilgilerinden girilebilir.
- **Revizyon ve yayın tarihleri:** İsteğe bağlı olarak birden fazla revizyon tarihi eklenebilir. İki dilli kutulu kapakta özetlerin solundaki makale bilgisi alanında geliş, revizyon, kabul ve yayın tarihleri birlikte gösterilir.
- **İki dilli makale türü:** “Araştırma Makalesi -- Research Article” gibi bir seçimde Türkçesi Öz panelinde, İngilizcesi Abstract panelinde yer alır.
- **Önerilen atıf konumu:** Atıf; şablonun varsayılan yerinde, yazar bilgileriyle özetler arasında, ilk sayfanın altında gösterilebilir ya da gizlenebilir.
- **Lisans metni hizası:** Sabit lisans metni ve lisans görseli ilk sayfanın altında sola, ortaya veya sağa hizalanabilir.
- **Daha akıllı Word aktarımı:** Türkçe ve İngilizce makale başlıkları, Word dosyasındaki sıradan bağımsız olarak doğru alanlara yerleşir.

![İki dilli kutulu kapak — 2.4.5 Word çıktısıyla kurgusal örnek ilk sayfa](docs/images/kilavuz/21-iki-dilli-kapak-ornegi.png)

Ayrıntılar için [Kullanım Kılavuzu](docs/KULLANIM_KILAVUZU.md)'na ve [sürüm notlarına](CHANGELOG.md) bakın.

## 2.3 ile gelenler

**Altıncı hazır şablon — İki dilli kutulu kapak:** A4 sayfada üst künye şeridi, ortalanmış Türkçe/İngilizce başlık ve yazar bilgileri, solda makale künyesi ve sağda gri özet paneli bulunan iki dilde bir ilk sayfa düzeni. Devam sayfalarında tek/çift sayfa üst bilgileri değişir; sayfa numarası altta yer alır. Hem düzenlenebilir Word hem Overleaf ZIP çıktısında kullanılabilir.

**Dergi tasarımı ve ayarları → İki dilli kutulu kapak** yolundan seçin. Örnek görseldeki ad, ISSN, URL, yazar ve metinler temsildir. Şablonun içinde gerçek bir derginin logosu veya kimlik bilgisi bulunmaz. Seçim, hesabınızda kayıtlı dergi adı, logo, ISSN, web adresi ve yayın notlarını korur; bunları ve üst/alt bilgileri daha sonra değiştirebilirsiniz.

![İki dilli kutulu kapak — kimliksiz örnek sayfa](static/previews/bilingual_panel.png)

## 2.2 ile gelenler

- **İlk sayfa dipnotları sayfanın altında:** Word çıktısındaki yazar/dipnot, etik beyan ve dergi açıklamaları gerçek ilk sayfa alt bilgi alanına yerleştirilir. Özet kısa olduğunda yukarı taşınmaz; sonraki sayfalarda tekrarlanmaz. Özelleştirilmiş ilk sayfa alt bilgisi de korunur. Daha önce indirilen Word belgeleri için çıktıyı yeniden oluşturun.
- **Beşinci hazır şablon — Sosyal bilimler:** Logolu gri dergi künyesi, ortalanmış başlık, yazar altında kurum bilgileri, 2,5 cm yan kenar boşlukları ve 1,5 satır aralığı. Türkçe özün ardından İngilizce özet ayrı sayfada başlar; uzun özetler devam edebilir. Dergi ve makale kimliği mevcut hesabınızdan gelir.
- **Özet başlığı ve üst bilgiler:** İngilizce özet başlığını “Extended Summary”, “Abstract” veya kendi ifadeniz olarak kaydedebilirsiniz. Yeni şablonda tek/çift sayfa üst bilgileri ve otomatik `{sayfa_araligi}` etiketi bulunur.

Yeni şablonu **Dergi tasarımı ve ayarları → Sosyal bilimler** yolundan seçin; İngilizce metni makalenin mevcut İngilizce özet alanına girin. Seçim, dergi tasarım ayarlarını uygular; logo ve dergi kimliğinizi özelleştirebilirsiniz. Yalnız İngilizce makalelerde özet kapakta bir kez yer alır.

![Sosyal bilimler şablonu — örnek sayfa](static/previews/scholarly.png)

## 2.1 ile gelenler

- **Word (.docx) çıktısı:** Başlıklar, paragraflar, tablolar ve kaynakça düzenlenebilir. Dergi kapakları, logo, makale bilgileri ve görseller dergi ayarlarına göre oluşturulur; Overleaf gerekmez.
- **Sayfa üst/alt bilgileri:** Mevcut düzen, tüm sayfalarda aynı, tek/çift sayfalarda farklı veya gizli. İlk sayfa ayrıca kapatılabilir, aynı düzeni kullanabilir veya özelleştirilebilir. Sol/orta/sağ metin, otomatik dergi/makale bilgileri, sayfa numarası, punto ve çizgi seçenekleri Word ve LaTeX'e birlikte uygulanır.
- **Atıftan kaynakçaya geçiş:** APA yazar–yıl atıfları, tek bir kaynakla eşleştiğinde Word/PDF içinde kaynakça kaydına bağlanır. Kaynakçada yer alan DOI/web adresi üzerinden yayına ulaşılır. Eşleşme özeti çıktı panelinde gösterilir; özellik dergi ayarlarından kapatılabilir.

### Word ve bağlantıların sınırları

Üst/alt bilgide tek/çift sayfa tercihi Microsoft Word ve LaTeX'te makalenin başlangıç sayfa numarasına göre çalışır. LibreOffice, çift sayıdan başlayan belgelerde bu tercihi belgedeki fiziksel sayfa sırasına göre yorumlayabilir; bu durumda son kontrolü Word veya LaTeX PDF üzerinde yapın.

Word mizanpajı düzenlenebilir; LaTeX ile piksel düzeyinde aynı sayfa ve satır sonlarını garanti etmez. Yazı tipinin bilgisayarda bulunması ve kullanılan Word sürümü görünümü etkiler. Çok uzun kapak bilgileri ve tablolar sonraki sayfaya devam edebilir; içerik kesilmez. PDF olarak yüklenen görsellerin ilk sayfası Word için görsele dönüştürülür. DOCX, formdaki yapılandırılmış makale verilerinden üretilir; sonradan düzenlediğiniz `.tex` dosyasını dönüştürmez.

Atıf eşleştirmesi `(Yılmaz, 2020)`, `Yılmaz (2020a)`, `(Kaya & Demir, 2021)` ve `Smith et al. (2022)` / `Smith vd. (2022)` gibi biçimleri destekler. Her kaynak APA biçiminde ayrı satırda olmalıdır. Aynı yazar/yıla ait birden fazla kayıt, tanınmayan kaynak biçimleri, numaralı atıf stilleri ve kısaltılmış çoklu yıl atıfları otomatik olarak tam eşleştirilemeyebilir. Kaynağın bilimsel doğruluğunu doğrulamaz ve eksik DOI/yazar/yıl uydurmaz. Bağlantıları son kontrolde gözden geçirin. Word ayarınıza bağlı olarak bağlantılar ⌘/Ctrl+tıklama ile açılır.

## 2.0 ile gelenler

- **Dergi hesabı:** Kullanıcı adı ve parola ile giriş; her hesapta ayrı dergi ayarları, logolar ve makale taslakları.
- **Dört başlangıç düzeni:** Klasik akademik, çağdaş editoryal, ortalanmış kapak ve yalın araştırma. Görsel sayfa örneklerinden seçim yapıp daha sonra özelleştirebilirsiniz.
- **Kalıcı dergi kimliği:** Türkçe/İngilizce ad, ISSN/e-ISSN, web adresi, logo ve logo boyutu, vurgu rengi, yazı tipi, punto, DOI konumu, sorumlu yazar işareti ve dipnot düzeni.
- **Makale arşivi ve otomatik kayıt:** Yarım kalan taslaklar diske kaydedilir. Aynı makale iki pencerede değişirse sessizce üzerine yazılmaz; ayrı kopya olarak koruyabilirsiniz.
- **Word içe aktarma:** `.docx` içindeki bölümler, paragraflar, tablolar ve desteklenen görseller kaynak sırasıyla düzenleyiciye taşınır.
- **Zengin tablo düzenleme:** Word/Excel'den yapıştırma, birleşik hücreler, hizalama, kalın/italik yazı, renkler ve uzun tablolar. Eski düz metin tabloları da desteklenir.
- **Bölümleri taşıma:** Sürükle bırak veya klavye ile sıralama; şekil ve tablo bağlantıları bölüm adı değişince kaybolmaz.
- **Kapak sığdırma:** Otomatik, sıkı ve yoğun seçenekleri; ilk sayfada makale bilgileri ve dipnot alanının birlikte düzenlenmesi.
- **Taşınabilir yedekler:** Dergi ön ayarları/logoları ve makale projeleri için JSON aktarımı.
- **Overleaf çıktısı:** `main.tex`, gerekli görseller ve kullanım açıklaması içeren ZIP.

![Dergi hesabı giriş ekranı](docs/images/login.png)

![Özelleştirilebilir dergi tasarımları](docs/images/journal-settings.png)

## İlk kullanım

Aşağıdaki adımların ekran görüntülü ve ayrıntılı anlatımı [Kullanım Kılavuzu](docs/KULLANIM_KILAVUZU.md)'ndadır.

1. **Hesap oluştur** sekmesinden dergi adını, kullanıcı adını ve parolayı belirleyin.
2. **Dergi ayarları** bölümündeki altı örnekten birini seçin. Seçimden sonra adı, logo, renk, tipografi ve dipnot alanlarını düzenleyin.
3. Kayıt göstergesinde ayarların kaydedildiğini görün. Sonraki girişinizde bu ayarlar geri gelir.
4. Yeni makale açın veya Word belgenizi içe aktarın. Makaleye özgü yazar, tarih, cilt/sayı, başlık, özet, etik beyan ve kaynakça bilgilerini kontrol edin.
5. Düzenlenebilir belge için **Word (.docx) oluştur → Word (.docx) indir** yolunu kullanın. PDF hazırlamak için **LaTeX Oluştur → ZIP İndir** yolunu kullanıp Overleaf'te **New Project → Upload Project** ile yükleyin ve **XeLaTeX** seçin.
6. **Dergi tasarımı ve ayarları → Sayfa üst ve alt bilgileri** bölümünden ilk/tek/çift sayfa düzenini seçin. Ayarlar sonraki oturumlarda korunur.

Word aktarımı düzenleme başlangıcıdır; resim olarak çizilmiş tablolar, Word şekilleri ve metin kutuları her belgede doğrudan çıkarılamayabilir. İçeriği, başlıkları, tablo sırasını ve görselleri çıktı öncesinde kontrol edin. Eksik etik beyan veya makale lisansı uygulama tarafından kendiliğinden doldurulmaz.

## Hesaplar ve veriler nerede?

Hesaplar **bu bilgisayardaki AI-ditor Plus kurulumuna aittir**. E-posta doğrulaması, bulut hesabı, cihazlar arasında otomatik eşitleme veya internet üzerinden ortak düzenleme bulunmaz. Amaç dergi ön ayarlarını ve makale taslaklarını düzenli biçimde saklamaktır. Uygulama yalnızca yerel bilgisayar adresinde çalışır.

Veriler uygulama paketinin dışında tutulduğu için sürüm güncellemesi dergi ayarlarını silmez:

| Sistem | Varsayılan veri klasörü |
| --- | --- |
| macOS | `~/Library/Application Support/AI-ditor Plus/` |
| Windows | `%LOCALAPPDATA%/AI-ditor Plus/` |
| Linux | `$XDG_DATA_HOME/aiditor-plus/` veya `~/.local/share/aiditor-plus/` |

Başka bilgisayara geçerken dergi ön ayarlarını ve makale projelerini JSON olarak dışa aktarın, yeni kurulumda hesap oluşturup dosyaları içe aktarın. Tam yerel yedek için uygulama kapalıyken veri klasörünün tamamını kopyalayın. Parolalar açık metin olarak saklanmaz; bu yerel hesap sistemi işletim sistemi düzeyindeki disk erişiminin yerine geçmez.

**JGTTR Formatter bağımsız bir uygulamadır.** AI-ditor Plus farklı veri klasörü, uygulama kimliği ve çalışma alanı kullanır.

## Kaynak koddan çalıştırma

Python 3.11 veya üzeri:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-desktop.txt
python app.py
```

Windows'ta ortamı `.venv\Scripts\activate` ile etkinleştirin. Sadece tarayıcıda kullanmak için `python app.py --browser`; tarayıcıyı otomatik açmadan başlatmak için `python app.py --no-browser --port 5051` kullanın. Meşgul bir bağlantı noktasındaki başka süreçler sonlandırılmaz.

Test verilerini kişisel verilerden ayırmak için `AIDITOR_DATA_DIR` ortam değişkenine ayrı bir klasör verin.

```sh
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -q
python -m playwright install chromium
python tests/browser_workflow.py
python tests/browser_races.py
python tests/browser_downloads.py
python tests/browser_docx.py
python tests/browser_scholarly.py
python tests/browser_bilingual_panel.py
```

macOS paketi: `bash build_mac.sh` · Windows paketi: `build_windows.bat` (Inno Setup gerektirir). GitHub Actions, değişikliklerde testleri; sürüm etiketlerinde macOS ve Windows paketlerini çalıştırır. Sürüm dosyaları her iki paket ve kontroller başarılı olduğunda yayımlanır.

## Lisans ve amaç

Bu proje akademik dergi editörlerinin işlerini kolaylaştırmak amacıyla, **kâr amacı güdülmeden** geliştirilmiştir. Yazılım **MIT lisansıyla** yayımlanır. Bu geliştirme amacı MIT'nin verdiği kullanım, değiştirme ve dağıtım haklarına ek bir kısıtlama getirmez. Yazılım lisansı, hazırladığınız makalelerin veya derginizin yayın lisansını belirlemez; makale lisansı ve lisans görseli dergi tarafından seçilir.

Copyright © 2025–2026 Alparslan Güvenç.

### 2.0.3 ZIP indirme düzeltmesi

Mac uygulamasındaki “arşiv desteklenmeyen bir biçimde” hatası düzeltildi. ZIP, açık dergi oturumuyla alınır ve kaydedilmeden önce doğrulanır. Eski sürümde indirilen hatalı dosyalar onarılamaz; kayıtlı makaleyi açıp LaTeX çıktısını yeniden oluşturun ve **ZIP İndir** düğmesiyle kaydedin. Güncelleme mevcut hesapları ve makaleleri korur.
