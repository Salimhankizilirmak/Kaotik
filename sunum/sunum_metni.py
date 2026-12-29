# -*- coding: utf-8 -*-
"""Slayt slayt konusma metni.

Hem sunum_olustur.py (PowerPoint konusmaci notlari) hem de
metin_pdf_olustur.py (yazdirilabilir konusma metni) bu listeyi kullanir.
Her oge: (slayt basligi, yaklasik sure, ne gosterilecek, konusma metni)
"""

METIN = [
    ('Kapak', '30 sn', 'Kapak slaytı açıkken hocaya ve sınıfa dön.',
     'Hocam, herkese merhaba. Ben Salimhan Kızılırmak. Bu dönemki ödevimde Ray–Ghosh kaotik sistemini '
     'inceledim. Sunumumun başlığı: “Ray–Ghosh Kaotik Sisteminin Analizi ve Parametre Taraması ile Daha Güçlü '
     'Kaotik Çalışma Noktasının Belirlenmesi”.\n\n'
     'Kısaca amacım şuydu: makalenin yazarlarının kullandığı ayardan daha güçlü kaos üreten ve bu kaosu uzun '
     'süre koruyan yeni bir ayar bulmak. Sunum yaklaşık on beş dakika sürecek.'),

    ('Sunum Akışı', '20 sn', 'Maddeleri sırayla eliyle göster.',
     'Sunumu sekiz bölümde anlatacağım. Önce sistemi neden seçtiğimi ve amacımı söyleyeceğim. Sonra sistemin '
     'matematiksel modelini, denge noktalarını ve Jacobian analizini göstereceğim. Ardından kullandığım sayısal '
     'yöntemleri ve yazarın çalışma noktasını yeniden ürettiğim sonuçları anlatacağım.\n\n'
     'Beşinci bölümden itibaren benim katkım başlıyor: parametre taraması, yeni çalışma noktası, Lyapunov ve '
     'fraktal boyut karşılaştırması ve son olarak sonuçlar.'),

    ('Sistem Seçimi ve Çalışmanın Amacı', '1 dk', 'Önce sol taraf, en sonda sağdaki “Yapılan işler” kutusu.',
     'Ödevin şartı, üzerinde henüz hiçbir mühendislik uygulaması yapılmamış üç boyutlu bir kaotik sistem '
     'seçmekti. Ben Ray ve Ghosh’un 2020’de International Journal of Bifurcation and Chaos dergisinde '
     'yayımladığı “Another new chaotic system” makalesini seçtim. Bu makalede devre, şifreleme ya da robotik '
     'gibi bir uygulama yok. Makalede bir “kaos kontrolü” bölümü var ama o da denklemlere eklenen bir '
     'parametrenin sadece teorik etkisi; bir uygulama değil.\n\n'
     'Yazarlar analizlerini b’yi 0,25’te sabit tutup sadece a’yı değiştirerek yapmışlar ve örnek olarak a '
     'eşittir 2,9’u kullanmışlar. Burada bir sorun var: bu doğrultuda a yaklaşık 3,04’e geldiğinde çeker yok '
     'oluyor ve yörüngeler sonsuza gidiyor. Yani sadece a’yı büyüterek daha güçlü kaos elde edemiyoruz.\n\n'
     'Bu yüzden benim amacım, a ve b’yi birlikte tarayarak hem daha güçlü hem de kalıcı kaos üreten yeni bir '
     'çalışma noktası bulmaktı. Sağ tarafta bu amaçla yaptığım işleri görüyorsunuz.'),

    ('Matematiksel Model', '50 sn', 'Önce soldaki üç denklemi, sonra diverjans formülünü göster.',
     'Sistem bu üç diferansiyel denklemden oluşuyor. x, y ve z durum değişkenleri; a ve b ise sistemin '
     'parametreleri, yani bir anlamda ayar düğmeleri.\n\n'
     'Sistemin dikkat çeken yanı çok basit olması: sadece iki doğrusal olmayan terim var, xy ve xz. Sondaki '
     'sabit b terimi sistemin simetrisini bozuyor. Bu yüzden Lorenz sistemindeki gibi iki kanatlı değil, tek '
     'sarmallı bir çeker oluşuyor.\n\n'
     'Diverjansı hesapladığımda “eksi bir artı, bir eksi a çarpı x” çıkıyor. Bu x’e bağlı olduğu için sistem '
     'her noktada hacmi daraltmıyor; ama çeker üzerindeki ortalaması negatif, yaklaşık eksi 0,86. Bu ortalama '
     'üç Lyapunov üstelinin toplamına eşit olmalı. Ben bu eşitliği hesaplarımın doğru olup olmadığını kontrol '
     'etmek için kullandım.'),

    ('Denge Noktaları', '1 dk', 'Sol tarafta adım adım in, sonra sağdaki iki tabloyu karşılaştır.',
     'Denge noktaları, sistemin hiç hareket etmediği, yani üç türevin de sıfır olduğu noktalar. Birinci '
     'denklemden z eşittir x eksi y, ikinci denklemden z eşittir xy çıkıyor. Bunları eşitleyince y ve z’yi x '
     'cinsinden yazabiliyorum. Üçüncü denklemde yerine koyunca “a x küp eksi b artı bir çarpı x eksi b eşittir '
     'sıfır” kübik denklemi çıkıyor. Bu denklemin kökleri, denge noktalarının x koordinatları.\n\n'
     'Kübik denklemin üç reel kökü olması için a’nın kırmızıyla yazdığım sınır değerden küçük olması gerekiyor. '
     'Bu eğri eyer-düğüm çatallanma eğrisi: bu eğri üzerinde iki denge noktası çarpışıp yok oluyor.\n\n'
     'Sağdaki tabloda görüldüğü gibi yazarın noktasında üç denge noktası var. Benim seçtiğim noktada ise b '
     'eşittir 0,35 için sınır değer 2,9755. a eşittir 3,00 bunun biraz üstünde kaldığı için sadece bir denge '
     'noktası, E1 kalıyor. Bu ayrıntı ileride önemli olacak.'),

    ('Jacobian Matrisi ve Kararlılık', '50 sn', 'Matrisi göster, sonra sağdaki E3 örnek kutusunu.',
     'Bir denge noktasının kararlı mı kararsız mı olduğunu anlamak için Jacobian matrisine bakıyoruz. Bu '
     'matris, o noktanın hemen etrafında sistemin nasıl davrandığını gösteriyor. Karakteristik denklem üçüncü '
     'dereceden bir polinom; katsayılarını c2, c1 ve c0 olarak çıkardım ve makaledeki ifadelerle aynı olduğunu '
     'kontrol ettim.\n\n'
     'Kararlılık için Routh–Hurwitz ölçütünü kullandım: buradaki üç koşulun birlikte sağlanması gerekiyor. '
     'Örnek olarak yazarın noktasındaki E3’e bakarsak, ilk iki koşul sağlanıyor ama c2 çarpı c1 eksi c0, '
     'eksi 0,286 çıkıyor. Negatif olduğu için E3 kararsız.\n\n'
     'Sonuçta bütün denge noktaları eyer-odak tipinde: yörüngeyi hem döndürüyor hem de itiyorlar. Kaos için '
     'gereken “kararsız ama sınırlı” ortam bu şekilde oluşuyor.'),

    ('Sayısal Yöntemler', '1 dk', 'Dört kutuyu soldan sağa sırayla göster.',
     'Kullandığım sayısal yöntemler bu dört kutuda. Faz portreleri için ödevde istendiği gibi MATLAB’ın ode45 '
     'çözücüsünü kullandım. Kaotik sistemlerde hata hızla büyüdüğü için toleransları çok sıkı tuttum.\n\n'
     'Lyapunov üstelleri için sabit adımlı, dördüncü mertebe Runge–Kutta yöntemini kendim yazdım. Sistemin '
     'yanında, küçük sapmaların nasıl büyüdüğünü gösteren varyasyonel denklemleri de çözüyorum. Her on adımda '
     'bir Gram–Schmidt işlemiyle bu sapma vektörlerini düzeltiyorum; aksi halde hepsi aynı yöne dönüp taşıyor. '
     'Bu, literatürdeki Benettin ve Wolf yöntemi.\n\n'
     'Çatallanma diyagramları için x’in yerel maksimumlarını kaydettim. Fraktal boyut için de Kaplan–Yorke '
     'formülünü ve Grassberger–Procaccia algoritmasını kullandım. Kodu vektörel yazdığım için binlerce '
     'parametre çiftini aynı anda hesaplayabildim; 4131 noktalık haritayı bu sayede çıkarabildim.'),

    ('Yazarın Çalışma Noktası: Faz Portreleri', '45 sn', 'Önce dört grafiği, sonra sağdaki Lyapunov değerini göster.',
     'Kodlarımın doğru çalıştığını göstermenin en iyi yolu, önce yazarın sonuçlarını yeniden üretmekti. Burada '
     'yazarın a eşittir 2,90, b eşittir 0,25 noktasındaki faz portreleri var: x-y, x-z, y-z düzlemleri ve üç '
     'boyutlu görünüm. Makaledeki çekerle aynı şekli elde ettim.\n\n'
     'Yörünge, ortadaki kararsız E3 noktasının etrafında dönerek açılıyor, sonra katlanıp tekrar içeri dönüyor. '
     'Buna “esneme ve katlama” mekanizması deniyor.\n\n'
     'Bu noktada en büyük Lyapunov üsteli 0,0521 çıktı. Üstellerin toplamı eksi 0,8587, ortalama diverjans '
     'eksi 0,8590. Bu iki sayının bu kadar yakın çıkması hesabın tutarlı olduğunu gösteriyor.'),

    ('Yazarın Kesiti: b = 0,25 Çatallanma Diyagramı', '50 sn',
     'Üst grafikte soldan sağa parmağınla dallanmayı takip et, sonra alttaki Lyapunov eğrisini göster.',
     'Bu, yazarın kesitinde, yani b eşittir 0,25’te, a’ya göre çatallanma diyagramı. Üst grafikte yatay eksen '
     'a, dikey eksen x’in maksimum değerleri. Soldan bakarsak önce tek bir çizgi var: sistem tek bir periyodik '
     'tur atıyor. a yaklaşık 2,49’da çizgi ikiye ayrılıyor, 2,72’de dörde ayrılıyor; buna periyot katlanması '
     'deniyor. Bu değerler makaledeki 2,491 ve 2,7234 ile uyumlu. Daha sonra nokta bulutu başlıyor, yani kaos.\n\n'
     'Alttaki grafikte Lyapunov üsteli var; kaotik bölgede sıfırın üstüne çıkıyor.\n\n'
     'a yaklaşık 3,036’da sınır krizi oluyor ve çeker yok oluyor. Bu kesitte bulabildiğim en büyük Lyapunov '
     'üsteli 0,059. Yani bu doğrultuda kalarak ciddi bir artış elde etmek mümkün değil.'),

    ('Ön Tarama: Geniş Parametre Bölgesi', '45 sn', 'Gri bölgeleri ve sağdaki (b) grafiğinde a = 40’a kadar uzanan ekseni göster.',
     'Ödevde daha yüksek parametrelere doğru gitmemiz isteniyordu. Bu yüzden önce geniş bir ön tarama yaptım. '
     'Solda a’yı 0,5’ten 8’e kadar, sağda yüksek değerleri görmek için 4’ten 40’a kadar taradım.\n\n'
     'Gri bölgeler yörüngenin sonsuza gittiği, yani sistemin patladığı yerler. Görüldüğü gibi kaos sadece '
     'küçük, hilal biçimli bir bantta var. Yüksek a değerlerinde ince bir bant daha var ama oradaki Lyapunov '
     'üsteli en fazla 0,056; yani yazarınkiyle aynı düzeyde. a 20’yi geçince ise bütün yörüngeler patlıyor.\n\n'
     'Bu sonuç bana şunu gösterdi: bu sistemde parametreleri rastgele büyütmek kaosu güçlendirmiyor. Bu yüzden '
     'ayrıntılı taramayı hilalin üzerinde yoğunlaştırdım.'),

    ('İki Parametreli Lyapunov Haritası', '1 dk',
     'ÖNEMLİ SLAYT, yavaş anlat. Önce eksenleri ve rengi söyle, sonra mavi daireyi, yeşil yıldızı ve kesikli çizgiyi göster.',
     'Bu, çalışmanın ana grafiği. Yatay eksen a, dikey eksen b; renk de en büyük Lyapunov üstelini gösteriyor. '
     'Renk ne kadar koyuysa kaos o kadar güçlü. 81’e 51, yani toplam 4131 noktada hesap yaptım.\n\n'
     'Mavi daire yazarın noktası, yeşil yıldız benim seçtiğim nokta. Görüldüğü gibi hilal yukarı doğru eğiliyor '
     've en koyu bölge yazarın noktasının sağ üstünde: a 2,95 ile 3,05, b 0,34 ile 0,36 arasında. Demek ki daha '
     'güçlü kaos için iki parametreyi birlikte artırmak gerekiyor.\n\n'
     'Mavi kesikli çizgiye de dikkat çekmek istiyorum: bu, az önce gösterdiğim eyer-düğüm eğrisi. En güçlü kaos '
     'bölgesi bu çizginin hemen ötesinde, yani sistemin tek denge noktasının olduğu tarafta.'),

    ('Kritik Tespit: Geçici Kaos Tuzağı', '1 dk',
     'ÖNEMLİ SLAYT. Önce soldaki pembe kutu, sonra sağdaki seçim ölçütleri.',
     'Burada çalışmanın bence en önemli tespiti var. Haritadaki en yüksek değer a eşittir 3,02, b eşittir '
     '0,36’daydı ve Lyapunov üsteli yaklaşık 0,098 görünüyordu. İlk bakışta en iyi nokta burası gibiydi.\n\n'
     'Ama bu noktayı uzun süre çalıştırdığımda yörünge bir süre kaotik dolaştı, sonra aniden çekerden kaçıp '
     'sonsuza gitti. Dört farklı başlangıç koşulu denedim; kaçış 1757 ile 2893 zaman birimi arasında oldu. Buna '
     'geçici kaos deniyor: sınır krizinden sonra kalıcı bir çeker kalmıyor, yörünge bir süre oyalanıp kaçıyor. '
     'Haritada her nokta sadece 900 birim çalıştırıldığı için bu görünmüyordu.\n\n'
     'Yani kısa Lyapunov hesabı yanıltıcı olabiliyor. Bu yüzden sağdaki üç seçim ölçütünü koydum: yörünge en '
     'az yüz bin zaman birimi sınırlı kalmalı, bunlar arasında Lyapunov üsteli en büyük olmalı ve seçilen nokta '
     'tek başına bir tepe değil, komşularıyla birlikte yüksek bir bölgede olmalı.'),

    ('Uzun Süreli Doğrulama: b = 0,35 Doğrultusu', '45 sn', 'Tablodaki pembe satırı (a = 3,000) ve a = 2,985 satırını göster.',
     'Bu ölçütlerle b eşittir 0,35 doğrultusunda on noktayı ayrıntılı test ettim. Her birini yüz bin zaman '
     'birimi çalıştırdım ve Lyapunov üstelini yirmi bin birim üzerinden hesapladım. Hepsi sınırlı kaldı.\n\n'
     'En yüksek değerler a 2,98 ile 3,00 arasında. 2,985’te değerin 0,012’ye düşmesi, kaotik bölgenin içindeki '
     'dar bir periyodik pencere.\n\n'
     'Ben a eşittir 3,00, b eşittir 0,35’i seçtim. Komşuları da yüksek olduğu için küçük bir sapmaya dayanıklı. '
     'Ayrıca bu noktada dört farklı başlangıç koşulu aynı çekere yerleşti.'),

    ('Yeni Noktanın Çevresi: Tek Parametreli Kesitler', '50 sn', 'Önce sol grafik, sonra sağ grafikte b ≈ 0,33 sonrasını göster.',
     'Seçtiğim noktanın çevresini görmek için iki kesit daha çıkardım. Solda b sabit 0,35’ken a’ya göre '
     'çatallanma var. Yine periyot katlanmasıyla kaosa giriliyor ama kaotik bölge daha geniş ve Lyapunov '
     'üsteli yazarın kesitine göre belirgin biçimde yüksek.\n\n'
     'Sağda a sabit 3,00’ken b’ye göre çatallanma var. b 0,33’ten sonra ikinci, daha güçlü bir kaotik bölge '
     'başlıyor ve b yaklaşık 0,366’da sınır krizi oluyor. Aslında b’yi 0,355 civarına çıkarınca Lyapunov '
     'üsteli biraz daha artıyor; ama orası krize çok yakın. Küçük bir sapma sistemi geçici kaos bölgesine '
     'atabileceği için güvenlik payı bırakıp 0,35’te kaldım.'),

    ('Yeni Çalışma Noktası: Faz Portreleri', '35 sn', 'x-y grafiğinde alt sınırı ve sol alttaki boşluğu göster.',
     'Bu da yeni noktadaki faz portreleri. Yazarla aynı başlangıç koşulunu ve aynı ode45 ayarlarını kullandım. '
     'Çeker yazarınkine göre daha geniş bir alan kaplıyor; özellikle y yönündeki alt sınır eksi 0,49’dan eksi '
     '0,67’ye inmiş. Ortadaki boşluk kapanmamış, sol alta kaymış.'),

    ('İki Çekerin Karşılaştırılması ve Fiziksel Yorum', '1 dk', 'Önce mavi ve kırmızıyı karşılaştır, sonra sağdaki kutuyu anlat.',
     'Burada iki çekeri üst üste görüyorsunuz: mavi yazarın, kırmızı benim noktam. Kırmızının daha geniş olduğu '
     'açıkça görülüyor.\n\n'
     'Peki neden daha güçlü kaos çıkıyor? Benim yorumum şu: yazarın noktasında yörünge E3 kararsız odağının '
     'etrafında dönüyordu. Yeni noktada E2 ve E3 çarpışıp yok olmuş. Çarpıştıkları yerde, x yaklaşık eksi 0,387 '
     'civarında, vektör alanının çok yavaşladığı bir “hayalet” bölge kalıyor. Yörünge burada yavaşlıyor, sonra '
     'tek kalan E1 noktası tarafından dışarı fırlatılıyor. Bu, yazarın noktasında olmayan ek bir esneme etkisi. '
     'Bu benim yorumum; kesinleştirmek için ayrıca analiz yapmak gerekir.\n\n'
     'Ayrıca çekerin gizli bir çeker olmadığını, E1 tarafından uyarılan bir çeker olduğunu test ettim: E1’in '
     'hemen yakınından başlayan bir yörünge doğrudan çekere yerleşiyor.'),

    ('Lyapunov Spektrumu Karşılaştırması', '1 dk',
     'ÖNEMLİ SLAYT. Tablonun pembe satırı, sonra alttaki iki kart, en son sağ üstteki grafik.',
     'Sayısal karşılaştırma bu tabloda. En büyük Lyapunov üsteli 0,0521’den 0,0885’e çıkıyor; bu yaklaşık yüzde '
     '70 artış demek.\n\n'
     'Bunun pratik anlamı şu: Lyapunov zamanı, yani küçük bir hatanın belirgin şekilde büyümesi için geçen '
     'süre, 19,2’den 11,3 zaman birimine iniyor. Sistemi ne kadar ileriye kadar tahmin edebileceğimiz süre '
     'yüzde 41 kısalıyor.\n\n'
     'İkinci üstel her iki noktada da sıfıra çok yakın; bu akış sistemlerinde beklenen bir durum ve hesabın '
     'yakınsadığını gösteriyor. Üçüncü üstelin mutlak değeri azalmış, yani sistem daha yavaş sıkışıyor. '
     'Toplamlar yine ortalama diverjansla uyumlu. Sağ üstteki grafikte de üstellerin zamanla sabit bir değere '
     'oturduğunu görüyoruz.'),

    ('Başlangıç Koşullarına Hassas Bağımlılık', '40 sn', 'Üst grafikte t ≈ 200 civarında ayrışmayı, alt grafikte kırmızı kesikli çizgiyi göster.',
     'Kaosun en doğrudan gösterimi bu. Aralarında sadece on üzeri eksi sekiz fark olan iki başlangıç koşulu '
     'aldım. Üstte iki yörünge başta üst üste; yaklaşık 193 zaman birimi sonra birbirinden ayrılıyorlar ve '
     'tamamen farklı davranmaya başlıyorlar.\n\n'
     'Altta aradaki mesafeyi logaritmik ölçekte çizdim. Mesafe yaklaşık on milyon kat büyüyor ve büyüme eğimi, '
     'kırmızı kesikli çizgiyle gösterdiğim Lyapunov üsteliyle uyumlu.'),

    ('Fraktal Boyutlar', '1 dk', 'Önce alttaki formül kutusu, sonra soldaki grafik ve sağdaki iki kart.',
     'Son olarak fraktal boyutları hesapladım. Kaotik çekerler tam sayı olmayan bir boyuta sahip: bir yüzeyden '
     'biraz fazla ama dolu bir hacim değil.\n\n'
     'İlk yöntem Kaplan–Yorke boyutu; Lyapunov üstellerinden hesaplanıyor. Üç boyutlu kaotik bir akış için '
     '“iki artı, lambda bir artı lambda iki, bölü lambda üçün mutlak değeri”. Yazarın noktasında 2,058, benim '
     'noktamda 2,123.\n\n'
     'İkinci yöntem korelasyon boyutu; doğrudan çekerin şeklinden hesaplanıyor. Soldaki grafikte log C’ye karşı '
     'log r çizdim; doğrusal kısmın eğimi boyutu veriyor. Yazarın noktasında 1,855, benim noktamda 2,064. İki '
     'yöntem de yeni çekerin daha karmaşık olduğunu gösteriyor. Teorinin beklediği gibi korelasyon boyutu '
     'Kaplan–Yorke boyutunun altında kalıyor.'),

    ('Sonuçlar', '1 dk', 'Önce üstteki üç kartı oku, sonra maddeleri kısaca geç.',
     'Sonuçları özetlersem: Denge noktalarının bir kübik denklemle belirlendiğini ve belli bir eğrinin ötesinde '
     'tek denge noktası kaldığını gösterdim. Yazarın çekerini ve çatallanma değerlerini yeniden üreterek '
     'kodlarımı doğruladım. Lyapunov haritası, kaotik bölgenin dar bir hilal olduğunu ve en güçlü kaosun iki '
     'parametre birlikte artırıldığında elde edildiğini gösterdi. Kısa hesapların geçici kaosu güçlü kaos gibi '
     'gösterebildiğini fark ettim ve uzun süreli test ekledim.\n\n'
     'Sonuç olarak a eşittir 3,00, b eşittir 0,35 noktasında Lyapunov üsteli yaklaşık yüzde 70 arttı; '
     'Kaplan–Yorke boyutu 2,123’e, korelasyon boyutu 2,064’e çıktı. Ayrıca bu sistemde daha yüksek parametreye '
     'gitmenin bir sınırı olduğunu da gösterdim: a 20’yi geçince sistem tamamen patlıyor.\n\n'
     'İleride korelasyon boyutunun tek bir değişkenden hesaplanması ve hayalet bölgenin daha ayrıntılı '
     'incelenmesi yapılabilir.'),

    ('Teşekkürler', '15 sn', 'Hocaya dön ve soruları bekle.',
     'Dinlediğiniz için teşekkür ederim. Bütün kodlar ve rapor GitHub deposunda; tek bir betiği çalıştırınca '
     'bütün şekiller ve sayılar yeniden üretiliyor. Sorularınız varsa cevaplamaya hazırım.'),
]
