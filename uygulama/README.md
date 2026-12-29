# Uygulama: Ray–Ghosh Kaotik Sistemi ile Görüntü Şifreleme

Dönem ödevinde bulunan yeni çalışma noktası (a = 3.00, b = 0.35) kullanılarak geliştirilmiş
kaos tabanlı görüntü şifreleme uygulaması. Ayrıntılı anlatım: `rapor/uygulama_raporu.pdf`.

## Çalıştırma (MATLAB veya GNU Octave)

```matlab
cd uygulama/matlab
uygulama_calistir                    % kameraman.png şifrelenir, çözülür, analiz edilir
```

Başka bir görüntü için:

```matlab
goruntuDosyasi = 'resim.png';
uygulama_calistir
```

Fonksiyonlar tek başına da kullanılabilir:

```matlab
anahtar = varsayilan_anahtar();      % a, b, (x0, y0, z0), geçiş süresi, h
C = rg_goruntu_sifrele(P, anahtar);  % P: uint8 görüntü (gri veya renkli)
Q = rg_goruntu_coz(C, anahtar);      % isequal(P, Q) == true
```

## Dosyalar

| Dosya | Görev |
|---|---|
| `uygulama_calistir.m` | Ana betik: şifreleme, çözme, güvenlik analizi, şekiller, `cikti/sonuclar.txt` |
| `rg_goruntu_sifrele.m` / `rg_goruntu_coz.m` | Karıştırma + ileri/geri yayılma ve tersi |
| `kaotik_anahtar_dizisi.m` | Ray–Ghosh yörüngesinden permütasyon ve anahtar baytları |
| `varsayilan_anahtar.m` | Parametreler ve örnek anahtar (geçerli anahtar kutusu açıklamada) |
| `guvenlik_olcutleri.m`, `npcr_uaci.m` | Entropi, ki-kare, korelasyon, NPCR, UACI |
| `rg_rk4_adim.m`, `sekil_kaydet.m` | RK4 adımı ve şekil kaydetme |
| `kameraman.png` | 256×256 test görüntüsü (scikit-image örnek verisi, CC0) |

Not: Akademik bir gösterimdir; kriptografik olarak denetlenmiş bir şifre değildir.
