# Ray–Ghosh Kaotik Sisteminin Analizi ve Güçlendirilmiş Kaotik Çalışma Noktası

*Mühendislik Sistemlerinde Kaotik Olaylar* dersi dönem ödevi (Dr. Öğr. Üyesi Berkay Emin).

Salimhan Kızılırmak — 260413017 — Hitit Üniversitesi, Lisansüstü Eğitim Enstitüsü, Bilgisayar Mühendisliği ABD, Tezli Yüksek Lisans.

## Seçilen sistem

A. Ray, D. Ghosh, "Another new chaotic system: bifurcation and chaos control",
*International Journal of Bifurcation and Chaos* 30 (2020) 2050161,
doi:[10.1142/S0218127420501618](https://doi.org/10.1142/S0218127420501618),
arXiv:[1911.11429](https://arxiv.org/abs/1911.11429).

```
dx/dt = -x + y + z
dy/dt =  x*y - z
dz/dt = -a*x*z + y + b
```

Makalede yalnızca matematiksel analiz (denge noktaları, Hopf çatallanması,
periyot katlanması, hızlı-yavaş dinamik) vardır. Devre, şifreleme vb. bir
mühendislik uygulaması yapılmamıştır.

## Sonuçların özeti

| | Yazar (a=2.90, b=0.25) | Yeni nokta (a=3.00, b=0.35) |
|---|---|---|
| λ1 | 0.0521 | 0.0885 (yaklaşık %70 artış) |
| λ2 | 0.0003 | 0.0001 |
| λ3 | −0.9111 | −0.7182 |
| Kaplan–Yorke boyutu | 2.058 | 2.123 |
| Denge noktası sayısı | 3 | 1 |

Başlangıç koşulu: (x0, y0, z0) = (0.3, 0.2, 0.1). Korelasyon boyutu ve diğer
değerler `rapor/rapor.pdf` içinde verilmiştir.

## Klasör yapısı

```
matlab/      MATLAB kodları (GNU Octave 8 ile de çalışır)
rapor/       LaTeX kaynak dosyası, şekiller ve derlenmiş rapor.pdf
sonuclar/    Hesaplanan sayısal sonuçlar (.mat, .txt)
```

## Çalıştırma

MATLAB'de `matlab/` klasörüne geçip:

```matlab
run_all
```

Betikler sırasıyla:

| Betik | İçerik |
|---|---|
| `S00_on_tarama` | Geniş aralıkta kaba Lyapunov taraması |
| `S01_faz_portreleri` | ode45 ile x-y, x-z, y-z ve 3B faz portreleri |
| `S02_denge_ve_ozdegerler` | Denge noktaları, Jacobian özdeğerleri, diverjans |
| `S03_catallanma_a` | b=0.25 ve b=0.35 kesitlerinde çatallanma + Lyapunov |
| `S04_catallanma_b` | a=3.00 kesitinde b'ye göre çatallanma |
| `S05_lyapunov_haritasi` | (a,b) düzleminde λ1 haritası |
| `S06_lyapunov_yakinsama` | Lyapunov spektrumu ve yakınsama grafiği |
| `S07_fraktal_boyutlar` | Kaplan–Yorke ve korelasyon (Grassberger–Procaccia) boyutu |
| `S08_hassasiyet` | Başlangıç koşullarına hassas bağımlılık |
| `S09_secim_dogrulama` | Geçici kaos testi, uzun süreli sınırlılık, kararsız manifold |
| `S10_rapor_degerleri` | Rapordaki sayıları `rapor/sonuclar_makro.tex` dosyasına yazar |

Raporu derlemek için:

```bash
cd rapor && pdflatex rapor.tex && pdflatex rapor.tex
```
