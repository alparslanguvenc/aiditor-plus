# Sürüm geçmişi

## 2.4.5 — 2026-12-02

- **Üst/alt simgeler ve Word denklemleri:** Word içe aktarma, karakter biçimi olarak verilmiş üst/alt simgeleri düz metne çeviriyor (σ² → “σ2”), denklem düzenleyicisiyle (OMML) yazılmış formülleri ise tamamen atlıyordu. Üst/alt simgeler artık `<sup>`/`<sub>` işaretleriyle korunur; OMML denklemleri kesir, üs/alt simge, kök, toplam/integral ve parantezleri koruyan doğrusal metne çevrilir. Word'den yapıştırılan metinde de üst/alt simge korunur. LaTeX'te `\textsuperscript`/`\textsubscript`, Word'de gerçek üst/alt simge olarak yazılır. Metin yazı tiplerinde bulunmayan Yunan harfleri ve matematik sembolleri LaTeX'te matematik yazı tipiyle (`\ensuremath`) basılır.
- **Word'de iki dilli kutulu kapak:** *Sıkı/Çok sıkı* (ve otomatik sıkılaştırma) Word çıktısında yazı boyutu, boşluk ve satır aralığını küçültür; uzun özetli kapaklar Microsoft Word'de tek sayfada kalır.
- **Makale dili:** Kapak bilgilerine `language` (Türkçe/İngilizce) eklendi. İngilizce makalelerde İngilizce başlık ana başlık, Türkçe başlık ikinci başlık olarak yazılır; Word içe aktarımı metnin dilinden seçimi yapar. Başlık alanlarının etiketleri ve sırası seçime göre değişir. Yalnızca İngilizce dergiler etkilenmez.
- **Belgeler:** PDF'te Acrobat ile düzeltme yaparken yazı tipi uyuşmazlığı için TeX Gyre yazı tiplerinin kurulması anlatıldı.

## 2.4.4 — 2026-12-02

- **Türkçe tablo/şekil etiketleri (PDF):** LaTeX çıktısında dil paketi yüklenmediği için tablo ve şekil başlıkları Türkçe makalelerde de “Table”/“Figure” etiketiyle yazılıyordu. Türkçe makalelerde `\tablename`/`\figurename` artık “Tablo”/“Şekil”; “Yalnızca İngilizce” modunda varsayılan etiketler kullanılır.
- **Word resim yazıları:** Word'ün *Resim Yazısı Ekle* özelliğiyle (SEQ alanı) oluşturulan başlıklar tanınmaya devam eder. Bölüm numaralı başlıklar (“Tablo 2.1”) artık doğru okunur, *Çizelge* (tablo) ile *Resim/Görsel/Grafik* (şekil) etiketleri tanınır. Şekil/tablo numarasında nokta kullanılabilir.

## 2.4.3 — 2026-11-11

- **DOI içe aktarma:** Word içe aktarma artık makalenin baş kısmında (ilk bölüm başlığından önce) veya ilk sayfa üst/alt bilgisinde “DOI:” etiketiyle ya da doi.org bağlantısıyla yazılmış DOI'yi DOI alanına aktarır. Metin ve kaynakçadaki DOI'ler alınmaz; elle girilmiş DOI korunur. DOI alanı boşsa çıktı panelinde önerilen atıfta DOI olmadığı bildirilir.
- **Önerilen atıf biçimi:** APA 7'ye uygun olarak dergi adından sonra virgül eklendi (Word). Boş bırakılan cilt/sayı alanlarının “x” yer tutucuları atıfta ve üst bilgi etiketlerinde görünmez (Word ve LaTeX).
- **Satır sonunda kelime bölme (yeni ayar):** Kapalı seçildiğinde PDF (LaTeX) çıktısında kelimeler tireyle bölünmez. Varsayılan açık; mevcut görünüm değişmez.
- **Sorumlu yazar bilgisi (yeni ayar):** İlk sayfadaki sorumlu yazar satırı “yalnızca ad ve e-posta” olarak ayarlanabilir; kurum bilgisi (LaTeX) ve ORCID (Sosyal bilimler şablonu, Word) gösterilmez. Varsayılan tüm bilgiler.

## 2.4.2 — 2026-11-06

- **Zotero/Mendeley/EndNote atıfları:** Word içe aktarma, paragraf metnini python-docx'in `Paragraph.text` özelliğiyle okuduğu için basit alanların (`w:fldSimple`) ve satır içi içerik denetimlerinin (`w:sdt`) içindeki metni atlıyordu. Bu yapılarla eklenen metin içi atıflar içe aktarımda kayboluyor, bu nedenle Word ve LaTeX çıktısında da görünmüyor ve kaynakçaya bağlanmıyordu. Paragraf ve tablo hücresi metni artık alan sonuçlarını, içerik denetimlerini, köprüleri ve izlenen eklemeleri de kapsayacak şekilde okunuyor; silinmiş metin, alan kodları, metin kutuları ve boş içerik denetimlerinin yer tutucuları dışarıda kalıyor.
- **Önerilen atıfta DOI:** Makalenin DOI'si önerilen atıfın sonuna `https://doi.org/…` bağlantısı olarak eklenir (Word ve LaTeX). Üst bilgi künyesine DOI eklenmez.
- **Atıfta dergi adı:** Önerilen atıf ve üst bilgi künyesi artık varsayılan olarak derginin Türkçe adını kullanır; önceki davranış (İngilizce ad) **Atıfta dergi adı** ayarıyla seçilebilir. “Yalnızca İngilizce” modunda İngilizce ad kullanılır.

## 2.4.1 — 2026-10-23

macOS'ta indirilen uygulamanın açılmadığı bildirimleri üzerine kurulum ve başlatma süreci iyileştirildi.

- **Intel Mac desteği:** macOS paketi yalnızca Apple Silicon (arm64) için derleniyordu ve Intel işlemcili Mac'lerde açılmıyordu. Intel için ayrı `AIditorPlus_Installer_Intel.dmg` eklendi; Apple Silicon paketi aynı adla (`AIditorPlus_Installer.dmg`) sürer. Derleme, her paketin beklenen işlemci mimarisinde üretildiğini doğrular.
- **Sessiz kapanma yerine açıklayıcı hata:** Paketlenmiş uygulama başlatma hatalarını bir uyarıyla bildirir ve ayrıntıları `~/Library/Logs/AI-ditor Plus/aiditor-plus.log` (Windows'ta `%LOCALAPPDATA%\AI-ditor Plus\aiditor-plus.log`) dosyasına yazar. Masaüstü penceresi oluşturulamazsa uygulama varsayılan tarayıcıda açılır.
- **İlk açılış rehberi:** Uygulama Apple noter onayına sahip olmadığından macOS ilk açılışı engeller. Kurulum diskine, README'ye ve kullanım kılavuzuna macOS 13–14 ve 15+ için adım adım izin verme talimatları eklendi.
- Hesaplar, dergi ayarları ve makaleler etkilenmez.

## 2.4.0 — 2026-10-20

Editör geri bildirimleri doğrultusunda makale ve dergi ayarlarına yeni seçenekler eklendi. Varsayılan değerler mevcut şablon görünümünü değiştirmez.

- **Kısa başlık:** Kapak bilgilerine üst bilgilerde kullanılan *Kısa Başlık* alanı eklendi. Boşsa makale başlığı kullanılır.
- **Otomatik sayfa aralığı:** Bitiş sayfası boş bırakıldığında son sayfa, mizanpajdan sonra hesaplanır (LaTeX'te `LastPage`, Word'de belge sonuna bağlı `PAGEREF` alanı). Künye, önerilen atıf ve `{sayfa_araligi}` üst bilgisi tek işlemde doğru sayfa aralığını gösterir.
- **İki dilli makale türü:** İki dilli kutulu kapakta “Türkçe -- English” makale türünün Türkçesi Öz paneline, İngilizcesi Abstract paneline yazılır.
- **Revizyon ve yayın tarihleri:** İsteğe bağlı, birden fazla revizyon tarihi girilebilir. İki dilli kutulu kapakta özetlerin solundaki alanda geliş, revizyon, kabul ve yayın tarihleri listelenir; diğer şablonlarda da revizyon tarihleri tarih satırlarına eklenir.
- **Lisans metni hizası:** Sabit dipnot/lisans metni ve lisans görseli sol, orta veya sağa hizalanabilir.
- **Önerilen atıf konumu:** Atıf; şablon varsayılanında, yazar bilgileriyle özetler arasında, ilk sayfa dipnotunda gösterilebilir ya da gizlenebilir.
- **Word içe aktarma:** Makale başlıklarının dili tanınır; İngilizce başlık önce gelse bile Türkçe ve İngilizce başlıklar doğru alanlara yerleştirilir.
- **Kısa yazar:** Alanın örnek metni yıl içermeyecek biçimde düzeltildi; daha önce yıl yazılmış kayıtlarda atıfta yıl tekrarlanmaz.

## 2.3.0 — 2026-10-02

Kullanıcının sağladığı Word sayfa düzeni, herhangi bir gerçek dergiye ait logo, ISSN, URL, yazar veya makale metni taşınmadan “İki dilli kutulu kapak” adlı altıncı hazır şablona uyarlandı. İlk sayfada künye bandı, iki dilde başlık ve solda makale bilgileri / sağda gri özet panelleri bulunur. Devam sayfalarında tek/çift sayfa üst bilgileri ve altta sayfa numarası desteklenir. Word ve LaTeX çıktıları, hesabın dergi kimliğini ve yüklenen logosunu kullanır; seçim mevcut kimlik ayarlarını korur. Önizleme temsili, kimliksiz örnek sayfadır.

Mevcut beş şablon ve JGTTR Formatter değiştirilmedi.

## 2.2.0 — 2026-09-28

Word çıktılarında ilk sayfa dipnotları, etik beyan, başlık açıklaması ve dergi notları sayfanın altındaki gerçek alt bilgi alanına taşındı. Kısa özetlerde yukarı çıkma sorunu giderildi. Kullanıcının ilk sayfa alt bilgisi korunur; kapak notları sonraki sayfalarda tekrarlanmaz. Gövde ayrı Word bölümünde devam eder ve sayfa numarası sıfırlanmaz. Eski Word dosyalarını düzeltmek için uygulamadan yeniden çıktı alın.

“Sosyal bilimler” adlı beşinci hazır şablon eklendi: logolu gri künye, güçlü ayraç, ortalanmış başlık, yazar altında kurum bilgileri, 2,5 cm yan kenar boşluğu, 1,5 satır aralığı ve ayrı sayfada İngilizce özet. “Extended Summary” başlığı özelleştirilebilir. Uzun İngilizce özetler kayıpsız devam eder; yalnız İngilizce makalelerde yinelenen özet oluşmaz. Word ve LaTeX desteklenir. Örnek sayfa ve varsayılan ayarlar herhangi bir gerçek dergi veya makalenin kimliğini içermez.

Tek/çift üst bilgilerde geniş dergi adları için yerleşim ve `{sayfa_araligi}` etiketi eklendi. Yeni şablondaki tablo/görsel genişlikleri metin alanına uyarlandı. Hesaplar, makaleler, atıf bağlantıları ve diğer dört şablon korunur. JGTTR Formatter değiştirilmez.

## 2.1.0 — 2026-09-28

Dört dergi düzeniyle doğrudan düzenlenebilir Word (.docx) çıktısı eklendi. Metinler, başlıklar, birleşik hücreli tablolar, kaynakça ve üst/alt bilgiler Word nesneleri olarak üretilir. PNG/JPG ve PDF görseller desteklenir; PDF görsellerin ilk sayfası Word'e görüntü olarak eklenir. Oturumlu indirme ve doğrulanmış, atomik yerel dosya kaydı Word için de kullanılır.

Üst ve alt bilgiler için ortak/tek/çift sayfa seçimi, ilk sayfaya özel içerik, sol/orta/sağ alanları, otomatik bilgi etiketleri, sayfa numarası, punto ve çizgi ayarları eklendi. Ayarlar hesapta ve JSON ön ayar yedeklerinde saklanır; LaTeX ve Word aynı tercihleri kullanır.

APA yazar–yıl atıfları tekil eşleşmede kaynakça kaydına bağlanır. Word yer işaretleri ve PDF içi bağlantılar kullanılır; kaynakların kendi DOI/URL bağlantıları korunur. Belirsiz veya tanınmayan kaynaklar için eşleşme özeti gösterilir. Kaynak metni değiştirilmez. Dergi ayarlarında kapatılabilir.

Yeni PDF görsel bileşeniyle macOS paketinin asgari sistem sürümü 13 oldu. Word ile LaTeX arasında yazı tipi, satır/sayfa sonu ve çok uzun kapak düzeni farklılıkları olabilir. Mevcut hesap, makale ve LaTeX/ZIP akışı korunur. JGTTR Formatter değiştirilmez.

## 2.0.3 — 2026-09-28

Mac masaüstü uygulamasında ZIP indirilirken oturum bilgisinin kaybolması ve giriş hatasının `.zip` uzantısıyla kaydedilmesi düzeltildi. İndirme açık oturum üzerinden yapılır; içerik türü ve ZIP imzası kontrol edilir. Masaüstünde arşiv bütünlüğü doğrulanır ve işletim sisteminin kaydetme penceresiyle dosyaya yazılır. İptal veya yazma hatasında önceki dosya korunur. Hesaplar ve kayıtlı dergi/makale verileri değişmez.

## 2.0.2 — 2026-09-08

Önceki kurulumlardan kalan özel dergi profillerini otomatik keşfeden ve listeleyen bölüm kaldırıldı. Eski profil erişim ve aktarım uçları kapatıldı; uygulama başka dergilerin yerel ön ayarlarını sunmaz. Dergi hesaplarına ait ayarlar ile kullanıcının seçtiği JSON yedeklerini içe/dışa aktarma korunur.

## 2.0.1 — 2026-09-08

Uygulama logosu sade bir A monogramı ve turkuaz artı işaretiyle yenilendi. Lacivert ve fildişi renklerini kullanan görsel kimlik; uygulama arayüzü, tarayıcı simgesi, macOS uygulama simgesi ve Windows uygulama/kurulum simgelerinde tutarlı biçimde kullanılıyor.

## 2.0.0 — 2026-09-08

Dergi ayarları artık yerel hesaplara bağlıdır. Her dergi kendi logo, sayfa düzeni, tipografi, künye ve dipnot ön ayarlarıyla yeniden açılır. Dört görsel başlangıç şablonu seçildikten sonra özelleştirilebilir; ön ayarlar görselleriyle birlikte yedeklenebilir.

Makale taslaklarına kalıcı arşiv, otomatik kayıt, kayıt hatası bildirimi ve aynı anda düzenleme çakışması koruması eklendi. Word içe aktarma, zengin Word/Excel tabloları, kaynak sırasını koruyan metin/tablo yapıştırma, bölüm kimliğiyle ilişkilendirme ve otomatik ilk sayfa sığdırma JGTTR Formatter'ın güncel yaklaşımından Plus'a uyarlandı.

İngilizce çıktılar, Unicode yazar bilgileri, uzun kaynak adresleri, dosya adları ve logo paketleme davranışı iyileştirildi. Hesaplar arası veri ayrımı, dosya/içerik doğrulaması ve güvenli yerel oturum kontrolleri eklendi. Başlatılırken meşgul porttaki süreci zorla kapatma kaldırıldı. Masaüstü penceresi kapanmadan önce bekleyen kayıtları tamamlar.

MIT lisansı ve kâr amacı gütmeyen akademik destek amacı arayüzde, dokümantasyonda ve dağıtım açıklamalarında belirtildi. JGTTR Formatter kaynakları ve kurulu uygulaması değiştirilmedi.
