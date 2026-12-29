# -*- coding: utf-8 -*-
"""Ray-Ghosh sunumunu (PowerPoint) olusturur.

Calistirma:  python3 sunum_olustur.py
Cikti:       Salimhan_Kizilirmak_Kaotik_Sunum.pptx
Sekiller ../rapor/sekiller klasorunden alinir.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

BURASI = os.path.dirname(os.path.abspath(__file__))
SEKIL = os.path.join(BURASI, '..', 'rapor', 'sekiller')
UYG_SEKIL = os.path.join(BURASI, '..', 'uygulama', 'rapor', 'sekiller')
UYG_MAKRO = os.path.join(BURASI, '..', 'uygulama', 'rapor', 'uyg_makro.tex')
# Hocaya gonderilecek surumde konusmaci notu bulunmaz
NOTLAR = False
CIKTI = os.path.join(BURASI, 'Salimhan_Kizilirmak_Kaotik_Sunum.pptx')

LACIVERT = RGBColor(0x14, 0x2B, 0x4C)
MAVI = RGBColor(0x00, 0x73, 0xBD)      # yazarin noktasi (MATLAB renkYazar)
KIRMIZI = RGBColor(0xD9, 0x33, 0x1A)   # yeni nokta (MATLAB renkYeni)
GRI = RGBColor(0x5A, 0x63, 0x70)
ACIK = RGBColor(0xF2, 0xF4, 0xF7)
BEYAZ = RGBColor(0xFF, 0xFF, 0xFF)
SIYAH = RGBColor(0x1E, 0x23, 0x2B)
FONT = 'Calibri'
MATH = 'Cambria Math'

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BOS = prs.slide_layouts[6]
SW, SH = prs.slide_width, prs.slide_height
sayac = [0]


import re
_INDIS = re.compile(r'(_\{[^}]*\}|_[A-Za-z0-9λ]+|\^\{[^}]*\}|\^[A-Za-z0-9₂]+)')


def runs_ekle(p, metin, ayarla):
    """Metni run'lara boler; _x alt indis, ^x ust indis olur. ayarla(run) bicimi uygular."""
    for parca in _INDIS.split(metin):
        if not parca:
            continue
        taban = None
        if _INDIS.fullmatch(parca):
            taban = '-25000' if parca[0] == '_' else '30000'
            parca = parca[1:].strip('{}')
        r = p.add_run()
        r.text = parca
        ayarla(r)
        if taban:
            r.font._element.set('baseline', taban)


def metin_kutusu(slide, x, y, w, h, satirlar, boyut=20, renk=SIYAH, font=FONT,
                 kalin=False, hiza=PP_ALIGN.LEFT, dikey=MSO_ANCHOR.TOP, aralik=1.1):
    """satirlar: str ya da [(metin, {ozellikler}) ...] listesi."""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = dikey
    tf.margin_left = tf.margin_right = Inches(0.05)
    if isinstance(satirlar, str):
        satirlar = [satirlar]
    for i, s in enumerate(satirlar):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = hiza
        p.line_spacing = aralik
        parcalar = s if isinstance(s, list) else [(s, {})]
        for metin, oz in parcalar:
            def ayarla(r, oz=oz):
                f = r.font
                f.name = oz.get('font', font)
                f.size = Pt(oz.get('boyut', boyut))
                f.bold = oz.get('kalin', kalin)
                f.italic = oz.get('italik', False)
                f.color.rgb = oz.get('renk', renk)
            runs_ekle(p, metin, ayarla)
    return tb


def maddeler(slide, x, y, w, h, liste, boyut=20, aralik_pt=8):
    """liste ogeleri: str, ('alt', str) ya da [(metin, oz), ...]"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    ilk = True
    for oge in liste:
        alt = isinstance(oge, tuple) and oge[0] == 'alt'
        icerik = oge[1] if alt else oge
        p = tf.paragraphs[0] if ilk else tf.add_paragraph()
        ilk = False
        p.space_after = Pt(aralik_pt if not alt else 4)
        p.line_spacing = 1.05
        isaret = p.add_run()
        isaret.text = ('    – ' if alt else '▪  ')
        isaret.font.size = Pt(boyut - (3 if alt else 0))
        isaret.font.color.rgb = GRI if alt else MAVI
        isaret.font.name = FONT
        parcalar = icerik if isinstance(icerik, list) else [(icerik, {})]
        for metin, oz in parcalar:
            def ayarla(r, oz=oz, alt=alt):
                r.font.name = oz.get('font', FONT)
                r.font.size = Pt(oz.get('boyut', boyut - (3 if alt else 0)))
                r.font.bold = oz.get('kalin', False)
                r.font.italic = oz.get('italik', False)
                r.font.color.rgb = oz.get('renk', GRI if alt else SIYAH)
            runs_ekle(p, metin, ayarla)
    return tb


def dikdortgen(slide, x, y, w, h, dolgu, cizgi=None, sekil=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(sekil, x, y, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = dolgu
    if cizgi is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = cizgi
        s.line.width = Pt(1.25)
    s.shadow.inherit = False
    return s


def resim(slide, ad, x, y, max_w, max_h, ortala=True, klasor=None):
    yol = os.path.join(klasor or SEKIL, ad)
    gw, gh = Image.open(yol).size
    oran = min(max_w / gw, max_h / gh)
    w, h = int(gw * oran), int(gh * oran)
    if ortala:
        x = x + (max_w - w) // 2
        y = y + (max_h - h) // 2
    return slide.shapes.add_picture(yol, x, y, w, h)


def notlar(slide, metin):
    if NOTLAR:
        slide.notes_slide.notes_text_frame.text = metin


def yeni_slayt(baslik, ust=None):
    sayac[0] += 1
    s = prs.slides.add_slide(BOS)
    dikdortgen(s, 0, 0, SW, Inches(1.05), LACIVERT)
    dikdortgen(s, 0, Inches(1.05), SW, Inches(0.06), KIRMIZI)
    metin_kutusu(s, Inches(0.5), Inches(0.12), Inches(12.3), Inches(0.85), baslik,
                 boyut=30, renk=BEYAZ, kalin=True, dikey=MSO_ANCHOR.MIDDLE)
    if ust:
        metin_kutusu(s, Inches(8.3), Inches(0.12), Inches(4.6), Inches(0.85), ust,
                     boyut=14, renk=RGBColor(0xB8, 0xC7, 0xDB), hiza=PP_ALIGN.RIGHT,
                     dikey=MSO_ANCHOR.MIDDLE)
    # alt bilgi
    metin_kutusu(s, Inches(0.5), Inches(7.05), Inches(9), Inches(0.35),
                 'S. Kızılırmak  ·  Ray–Ghosh sisteminde daha güçlü kaotik çalışma noktası',
                 boyut=11, renk=GRI)
    metin_kutusu(s, Inches(11.8), Inches(7.05), Inches(1.0), Inches(0.35), str(sayac[0]),
                 boyut=11, renk=GRI, hiza=PP_ALIGN.RIGHT)
    return s


def kart(slide, x, y, w, h, ust, deger, alt=None, renk=MAVI):
    dikdortgen(slide, x, y, w, h, ACIK)
    dikdortgen(slide, x, y, Inches(0.09), h, renk)
    metin_kutusu(slide, x + Inches(0.25), y + Inches(0.12), w - Inches(0.35), Inches(0.4),
                 ust, boyut=14, renk=GRI)
    metin_kutusu(slide, x + Inches(0.25), y + Inches(0.48), w - Inches(0.35), Inches(0.7),
                 deger, boyut=30, renk=renk, kalin=True)
    if alt:
        metin_kutusu(slide, x + Inches(0.25), y + h - Inches(0.5), w - Inches(0.35),
                     Inches(0.4), alt, boyut=12, renk=GRI)


def tablo(slide, x, y, w, h, veri, sutun_gen=None, boyut=15, vurgu_satir=None):
    sat, sut = len(veri), len(veri[0])
    t = slide.shapes.add_table(sat, sut, x, y, w, h).table
    if sutun_gen:
        for j, g in enumerate(sutun_gen):
            t.columns[j].width = Inches(g)
    for i in range(sat):
        for j in range(sut):
            c = t.cell(i, j)
            c.text = ''
            p = c.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if j > 0 else PP_ALIGN.LEFT
            baslik = i == 0
            vurgu = vurgu_satir is not None and i in vurgu_satir

            def ayarla(r, baslik=baslik, vurgu=vurgu):
                r.font.name = FONT
                r.font.size = Pt(boyut)
                r.font.color.rgb = BEYAZ if baslik else SIYAH
                r.font.bold = baslik or vurgu
            runs_ekle(p, str(veri[i][j]), ayarla)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.margin_top = c.margin_bottom = Inches(0.03)
            c.fill.solid()
            if baslik:
                c.fill.fore_color.rgb = LACIVERT
            elif vurgu:
                c.fill.fore_color.rgb = RGBColor(0xFB, 0xE4, 0xDF)
            else:
                c.fill.fore_color.rgb = ACIK if i % 2 else BEYAZ
    return t


I = Inches

# ---------------------------------------------------------------- 1 KAPAK
sayac[0] += 1
s = prs.slides.add_slide(BOS)
dikdortgen(s, 0, 0, SW, SH, LACIVERT)
dikdortgen(s, 0, I(4.55), SW, I(0.07), KIRMIZI)
metin_kutusu(s, I(0.8), I(0.55), I(11.5), I(0.5),
             'T.C. HİTİT ÜNİVERSİTESİ  ·  LİSANSÜSTÜ EĞİTİM ENSTİTÜSÜ  ·  BİLGİSAYAR MÜHENDİSLİĞİ ABD',
             boyut=14, renk=RGBColor(0xB8, 0xC7, 0xDB))
metin_kutusu(s, I(0.8), I(1.45), I(11.7), I(2.0),
             ['Ray–Ghosh Kaotik Sisteminin Analizi ve',
              'Parametre Taraması ile Daha Güçlü Kaotik',
              'Çalışma Noktasının Belirlenmesi'],
             boyut=36, renk=BEYAZ, kalin=True, aralik=1.0)
metin_kutusu(s, I(0.8), I(3.65), I(11.5), I(0.6),
             'Mühendislik Sistemlerinde Kaotik Olaylar — Dönem Ödevi Sunumu',
             boyut=20, renk=RGBColor(0xDD, 0xE5, 0xF0))
metin_kutusu(s, I(0.8), I(4.95), I(7), I(1.6),
             [[('Salimhan KIZILIRMAK', {'kalin': True, 'boyut': 22})],
              '260413017  ·  Bilgisayar Mühendisliği Tezli YL',
              'Ders sorumlusu: Dr. Öğr. Üyesi Berkay EMİN'],
             boyut=16, renk=BEYAZ, aralik=1.25)
metin_kutusu(s, I(8.5), I(6.4), I(4.3), I(0.5), 'Çorum · 2026', boyut=16,
             renk=RGBColor(0xB8, 0xC7, 0xDB), hiza=PP_ALIGN.RIGHT)
notlar(s, 'Hocam merhaba. Ödevimde Ray ve Ghosh\'un 2020 yılında IJBC dergisinde yayımladığı üç boyutlu '
          'kaotik sistemi inceledim. Amacım, yazarların kullandığı çalışma noktasından daha güçlü kaos üreten '
          've uzun süre kararlı biçimde gözlenebilen yeni bir çalışma noktası bulmaktı. Yaklaşık 15 dakikada '
          'modeli, yöntemleri, parametre taramasını ve sonuçları anlatacağım.')

# ---------------------------------------------------------------- 2 AKIS
s = yeni_slayt('Sunum Akışı')
adimlar = [('1', 'Sistem seçimi ve amaç'), ('2', 'Matematiksel model, denge noktaları, Jacobian'),
           ('3', 'Sayısal yöntemler'), ('4', 'Yazarın çalışma noktası'),
           ('5', 'Parametre taraması ve geçici kaos'), ('6', 'Yeni çalışma noktası'),
           ('7', 'Lyapunov spektrumu ve fraktal boyutlar'), ('8', 'Uygulama: kaotik görüntü şifreleme'),
           ('9', 'Sonuçlar')]
for k, (no, ad) in enumerate(adimlar):
    sut, sat = k // 5, k % 5
    x, y = I(0.9 + sut * 6.1), I(1.45 + sat * 1.08)
    d = dikdortgen(s, x, y, I(0.75), I(0.75), MAVI if k < 5 else KIRMIZI, sekil=MSO_SHAPE.OVAL)
    metin_kutusu(s, x, y, I(0.75), I(0.75), no, boyut=24, renk=BEYAZ, kalin=True,
                 hiza=PP_ALIGN.CENTER, dikey=MSO_ANCHOR.MIDDLE)
    metin_kutusu(s, x + I(0.95), y, I(4.9), I(0.75), ad, boyut=22, dikey=MSO_ANCHOR.MIDDLE)
notlar(s, 'Sunumu sekiz bölümde anlatacağım. İlk dört bölüm sistemin tanıtımı ve yazarın sonuçlarının '
          'yeniden üretilmesi, son dört bölüm ise benim katkım olan parametre taraması ve yeni noktanın analizi.')

# ---------------------------------------------------------------- 3 AMAC
s = yeni_slayt('Sistem Seçimi ve Çalışmanın Amacı')
maddeler(s, I(0.6), I(1.45), I(7.3), I(5.4), [
    [('Seçilen makale: ', {'kalin': True}),
     ('A. Ray, D. Ghosh, “Another new chaotic system: bifurcation and chaos control”, ', {}),
     ('Int. J. Bifurcation and Chaos', {'italik': True}), (' 30 (2020) 2050161', {})],
    [('Ödev şartı: ', {'kalin': True}), ('hiçbir mühendislik uygulaması yapılmamış sistem', {})],
    ('alt', 'Makalede devre, şifreleme, robotik vb. uygulama yok'),
    ('alt', '“Kaos kontrolü” bölümü yalnızca teorik bir ε parametresi analizi'),
    [('Yazarın incelemesi: ', {'kalin': True}), ('b = 0.25 sabit, yalnızca a değişiyor; örnek nokta a = 2.9', {})],
    [('Sorun: ', {'kalin': True}), ('a ≈ 3.04’te sınır krizi → çeker yok oluyor; a’yı tek başına artırmak işe yaramıyor', {})],
    [('Amaç: ', {'kalin': True, 'renk': KIRMIZI}),
     ('a ve b birlikte taranarak daha güçlü ve ', {}), ('kalıcı', {'kalin': True}),
     (' kaos üreten yeni bir çalışma noktası bulmak', {})],
], boyut=19)
dikdortgen(s, I(8.3), I(1.55), I(4.5), I(4.9), ACIK)
metin_kutusu(s, I(8.55), I(1.7), I(4.1), I(0.5), 'Yapılan işler', boyut=18, kalin=True, renk=LACIVERT)
maddeler(s, I(8.55), I(2.25), I(4.1), I(4.2), [
    'Denge noktaları, Jacobian, özdeğerler',
    'ode45 ile faz portreleri',
    'Çatallanma diyagramları',
    '4131 noktalık Lyapunov haritası',
    'Uzun süreli sınırlılık testi',
    'Kaplan–Yorke ve korelasyon boyutu',
    'Tüm kodlar MATLAB (Octave uyumlu)'], boyut=16, aralik_pt=6)
notlar(s, 'Ödevin şartı, üzerinde henüz devre, şifreleme gibi bir mühendislik uygulaması yapılmamış bir '
          'sistem seçmekti. Ray–Ghosh makalesinde yalnızca matematiksel analiz var: denge noktaları, Hopf '
          'çatallanması, periyot katlanması ve teorik bir kaos kontrolü. Yazarlar b\'yi 0.25\'te sabit tutup '
          'sadece a\'yı değiştirmişler ve a=2.9\'u örnek almışlar. Ama bu kesitte a yaklaşık 3.04\'te çeker sınır '
          'kriziyle yok oluyor. Yani daha yüksek a ile daha güçlü kaos bu doğrultuda mümkün değil. Bu yüzden ben '
          'iki parametreyi birlikte taradım.')

# ---------------------------------------------------------------- 4 MODEL
s = yeni_slayt('Matematiksel Model')
dikdortgen(s, I(0.6), I(1.5), I(5.6), I(2.6), ACIK)
metin_kutusu(s, I(0.9), I(1.65), I(5.2), I(2.4),
             ['ẋ = −x + y + z', 'ẏ = xy − z', 'ż = −axz + y + b'],
             boyut=34, font=MATH, renk=LACIVERT, aralik=1.25, dikey=MSO_ANCHOR.MIDDLE)
metin_kutusu(s, I(0.6), I(4.3), I(5.6), I(0.5), 'a > 0, b > 0 sistem parametreleri',
             boyut=16, renk=GRI, hiza=PP_ALIGN.CENTER)
maddeler(s, I(6.7), I(1.5), I(6.2), I(5.4), [
    [('Yalnızca iki doğrusal olmayan terim: ', {'kalin': True}), ('xy ve xz', {})],
    [('Sabit terim b ', {'kalin': True}), ('simetriyi bozar → tek sarmallı (single-scroll) çeker', {})],
    [('Diverjans:', {'kalin': True})],
    [('∇·f = −1 + (1 − a)x', {'font': MATH, 'renk': LACIVERT, 'boyut': 22})],
    ('alt', 'x’e bağlı → her yerde düzgün sönümlü değil'),
    ('alt', 'Ama çeker üzerindeki ortalaması negatif (≈ −0.86)'),
    [('Kontrol ölçütü: ', {'kalin': True}), ('λ₁ + λ₂ + λ₃ = ⟨∇·f⟩ olmalı', {})],
], boyut=19)
notlar(s, 'Sistem üç adi diferansiyel denklemden oluşuyor. Sadece iki doğrusal olmayan terim var: xy ve xz. '
          'Sabit b terimi simetriyi bozduğu için Lorenz gibi iki kanatlı değil, tek sarmallı bir çeker oluşuyor. '
          'Diverjans x\'e bağlı, yani her noktada hacim daralmıyor; a>1 için x yeterince negatifse hacim '
          'genişliyor. Ama çeker üzerinde zaman ortalaması negatif. Bu ortalama, Lyapunov üstellerinin toplamına '
          'eşit olmalı; ben bunu hesaplarımın doğruluğunu kontrol etmek için kullandım.')

# ---------------------------------------------------------------- 5 DENGE
s = yeni_slayt('Denge Noktaları')
maddeler(s, I(0.6), I(1.4), I(6.3), I(5.6), [
    [('ẋ = 0 → z = x − y,   ẏ = 0 → z = xy', {})],
    [('⇒  y = x/(1+x),   z = x²/(1+x)', {'font': MATH, 'renk': LACIVERT})],
    [('ż = 0’da yerine koyunca kübik denklem:', {})],
    [('a x³ − (b+1) x − b = 0', {'font': MATH, 'renk': LACIVERT, 'boyut': 26, 'kalin': True})],
    [('Üç reel kök koşulu (diskriminant > 0):', {})],
    [('a < a_c(b) = 4(b+1)³ / (27b²)', {'font': MATH, 'renk': KIRMIZI, 'boyut': 24, 'kalin': True})],
    ('alt', 'a = a_c(b): eyer-düğüm (saddle-node) çatallanma eğrisi'),
    ('alt', 'b = 0.35 için a_c = 2.9755 → a = 3.00 bu eğrinin ötesinde'),
], boyut=19, aralik_pt=7)
tablo(s, I(7.2), I(1.6), I(5.6), I(2.6), [
    ['a = 2.90, b = 0.25', 'Konum', 'Özdeğerler'],
    ['E₁', '(0.740, 0.425, 0.315)', '0.857; −1.631 ± 1.200i'],
    ['E₂', '(−0.513, −1.052, 0.540)', '0.487; −0.256 ± 1.437i'],
    ['E₃', '(−0.227, −0.294, 0.067)', '−0.761; 0.096 ± 1.022i'],
], sutun_gen=[1.55, 2.0, 2.05], boyut=13)
tablo(s, I(7.2), I(4.55), I(5.6), I(1.0), [
    ['a = 3.00, b = 0.35', 'Konum', 'Özdeğerler'],
    ['E₁ (tek)', '(0.775, 0.437, 0.338)', '0.908; −1.729 ± 1.215i'],
], sutun_gen=[1.55, 2.0, 2.05], boyut=13, vurgu_satir=[1])
metin_kutusu(s, I(7.2), I(5.75), I(5.6), I(1.0),
             'Tüm denge noktaları eyer-odak (kararsız). Yeni noktada E₂ ve E₃ çarpışıp yok olmuş.',
             boyut=15, renk=GRI)
notlar(s, 'Denge noktalarını bulmak için türevleri sıfıra eşitledim. İlk iki denklemden y ve z\'yi x cinsinden '
          'yazınca üçüncü denklem a x küp eksi (b+1) x eksi b eşittir sıfır kübik denklemine dönüşüyor. '
          'Bu kübiğin üç reel kökü olması için a, a_c(b)=4(b+1)³/(27b²) değerinden küçük olmalı. Bu eğri '
          'eyer-düğüm çatallanma eğrisi; üzerinde iki denge noktası çarpışıp yok oluyor. Yazarın noktasında '
          'üç denge noktası var ve üçü de eyer-odak, yani kararsız. Benim seçtiğim noktada ise a=3.00, '
          'a_c=2.9755\'in biraz üstünde; bu yüzden sadece E1 kalıyor.')

# ---------------------------------------------------------------- 6 JACOBIAN
s = yeni_slayt('Jacobian Matrisi ve Kararlılık')
dikdortgen(s, I(0.6), I(1.5), I(5.4), I(2.4), ACIK)
metin_kutusu(s, I(0.8), I(1.55), I(1.2), I(2.3), 'J =', boyut=30, font=MATH, renk=LACIVERT,
             dikey=MSO_ANCHOR.MIDDLE)
jt = tablo(s, I(2.0), I(1.75), I(3.6), I(1.9), [
    ['−1', '1', '1'], ['y', 'x', '−1'], ['−az', '1', '−ax']], boyut=22)
for i in range(3):
    for j in range(3):
        c = jt.cell(i, j)
        c.fill.solid(); c.fill.fore_color.rgb = ACIK
        r = c.text_frame.paragraphs[0].runs[0]
        r.font.color.rgb = LACIVERT; r.font.bold = False; r.font.name = MATH
        c.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
maddeler(s, I(0.6), I(4.15), I(5.6), I(2.8), [
    [('det(λI − J) = λ³ + c₂λ² + c₁λ + c₀', {'font': MATH, 'renk': LACIVERT})],
    [('c₂ = 1 + (a − 1)x', {'font': MATH})],
    ('alt', 'c₁, c₀ denge noktasında yalnızca x*’a bağlı (makale ile aynı)'),
], boyut=18)
metin_kutusu(s, I(6.5), I(1.45), I(6.3), I(0.5), 'Routh–Hurwitz ölçütü (kararlılık için):',
             boyut=19, kalin=True, renk=LACIVERT)
metin_kutusu(s, I(6.5), I(1.95), I(6.3), I(0.6), 'c₂ > 0,   c₀ > 0,   c₂c₁ > c₀',
             boyut=24, font=MATH, renk=SIYAH)
dikdortgen(s, I(6.5), I(2.8), I(6.3), I(2.0), ACIK)
metin_kutusu(s, I(6.75), I(2.9), I(5.9), I(1.9), [
    [('Örnek: yazarın noktasında E₃', {'kalin': True})],
    [('c₂ = 0.568,  c₁ = 0.906,  c₀ = 0.801', {'font': MATH})],
    [('c₂c₁ − c₀ = ', {'font': MATH}), ('−0.286 < 0', {'font': MATH, 'renk': KIRMIZI, 'kalin': True})],
    [('→ E₃ kararsız (Hopf: a* ≈ 1.524’te kararlılığını kaybediyor)', {'renk': GRI})]],
    boyut=18, aralik=1.2)
maddeler(s, I(6.5), I(5.05), I(6.3), I(1.9), [
    'Her denge noktasında bir pozitif reel ya da reel kısmı pozitif kompleks çift var → eyer-odak',
    'Kaos için gerekli “kararsız ama sınırlı” ortam sağlanıyor'], boyut=16, aralik_pt=4)
notlar(s, 'Jacobian matrisi bu şekilde. Karakteristik polinomun katsayılarını genel olarak çıkardım; denge '
          'noktasında y ve z, x cinsinden yazıldığı için katsayılar sadece x*\'a bağlı kalıyor ve makaledeki '
          'ifadelerle birebir aynı. Kararlılık için Routh–Hurwitz ölçütünü kullandım. Örneğin yazarın '
          'noktasında E3 için c2 ve c0 pozitif ama c2c1−c0 negatif çıkıyor, yani E3 kararsız. Yazarlar E3\'ün '
          'a yaklaşık 1.524\'te Hopf çatallanmasıyla kararlılığını kaybettiğini göstermiş. Sonuçta bütün '
          'denge noktaları eyer-odak tipinde.')

# ---------------------------------------------------------------- 7 YONTEM
s = yeni_slayt('Sayısal Yöntemler')
kutular = [
    ('Faz portreleri', MAVI, ['MATLAB ode45 (Dormand–Prince 4(5))', 'RelTol 1e−9, AbsTol 1e−11',
                               'MaxStep 0.05, ilk 300 birim atılır']),
    ('Lyapunov spektrumu', MAVI, ['Sabit adımlı RK4, h = 0.01', 'Sistem + varyasyonel denklemler v̇ = J v',
                                   'Her 10 adımda Gram–Schmidt (Benettin/Wolf)', '500 geçiş + 5000 birim ortalama']),
    ('Çatallanma', MAVI, ['600 birim geçiş, 400 birim kayıt', 'x(t)’nin yerel maksimumları',
                           'Parabolik interpolasyon (ẋ = 0 Poincaré kesiti)']),
    ('Fraktal boyutlar', KIRMIZI, ['Kaplan–Yorke: D_KY = 2 + (λ₁+λ₂)/|λ₃|', 'Grassberger–Procaccia: C(r) ∝ r^D₂',
                                    'M = 10000 nokta, Theiler w = 10', 'Ölçekleme: 0.004 ≤ r ≤ 0.05']),
]
for k, (bas, renk, icerik) in enumerate(kutular):
    x = I(0.5 + k * 3.15)
    dikdortgen(s, x, I(1.5), I(2.95), I(4.6), ACIK)
    dikdortgen(s, x, I(1.5), I(2.95), I(0.6), renk)
    metin_kutusu(s, x, I(1.5), I(2.95), I(0.6), bas, boyut=18, renk=BEYAZ, kalin=True,
                 hiza=PP_ALIGN.CENTER, dikey=MSO_ANCHOR.MIDDLE)
    maddeler(s, x + I(0.1), I(2.25), I(2.8), I(3.8), icerik, boyut=15, aralik_pt=8)
metin_kutusu(s, I(0.5), I(6.3), I(12.3), I(0.6),
             'Kod vektörel yazıldı: binlerce (a, b) çifti aynı anda integre ediliyor → 4131 noktalık harita makul sürede.',
             boyut=16, renk=GRI, hiza=PP_ALIGN.CENTER)
notlar(s, 'Faz portreleri için ödevde istendiği gibi ode45 kullandım; kaotik yörüngede hata hızlı büyüdüğü için '
          'toleransları sıkı tuttum. Lyapunov üstelleri için ise sabit adımlı RK4 kullandım, çünkü varyasyonel '
          'denklemlerin sistemle aynı zaman noktalarında çözülmesi ve Gram–Schmidt\'in eşit aralıklarla yapılması '
          'gerekiyor. Benettin/Wolf yöntemi: üç tane pertürbasyon vektörünü Jacobian ile ilerletip her 0.1 zaman '
          'biriminde ortonormalleştiriyorum, normların logaritmalarının ortalaması Lyapunov üstellerini veriyor. '
          'Çatallanma diyagramı için x\'in yerel maksimumlarını aldım. Boyutlar için Kaplan–Yorke ve '
          'Grassberger–Procaccia yöntemlerini kullandım. Adım boyunu h=0.005 ile kontrol ettim, fark 0.002\'nin altında.')

# ---------------------------------------------------------------- 8 YAZAR FAZ
s = yeni_slayt('Yazarın Çalışma Noktası: Faz Portreleri', 'a = 2.90, b = 0.25, X₀ = (0.3, 0.2, 0.1)')
resim(s, 'faz_yazar.png', I(0.4), I(1.25), I(7.4), I(5.75))
maddeler(s, I(8.0), I(1.6), I(4.9), I(5.2), [
    'Makalenin Şekil 3–4’teki çekeri yeniden üretildi',
    'Tek sarmallı yapı: yörüngeler kararsız odak E₃ etrafında dönerek genişliyor',
    '“Esneme ve katlama” → Rössler tipi mekanizma',
    [('λ = (', {}), ('0.0521', {'kalin': True, 'renk': MAVI}), (', 0.0003, −0.9111)', {})],
    [('D_KY = ', {}), ('2.058', {'kalin': True, 'renk': MAVI})],
    [('Σλ = −0.8587 ≈ ⟨∇·f⟩ = −0.8590 ✓', {})],
], boyut=18)
notlar(s, 'Kodlarımın doğruluğunu kontrol etmenin en güvenilir yolu, yazarın sonuçlarını yeniden üretmekti. '
          'Aynı parametre ve başlangıç koşuluyla makaledeki çekeri elde ettim. Yörüngeler E3 kararsız odağı '
          'etrafında dönüp genişliyor, sonra katlanıp geri geliyor; bu Rössler tipi esneme-katlama mekanizması. '
          'Bu noktada en büyük Lyapunov üsteli 0.0521, ikincisi sıfıra çok yakın, üçüncüsü negatif. Toplam '
          '−0.8587, ortalama diverjans −0.8590; bu uyum hesabın tutarlı olduğunu gösteriyor.')

# ---------------------------------------------------------------- 9 CATALLANMA b=0.25
s = yeni_slayt('Yazarın Kesiti: b = 0.25 Çatallanma Diyagramı')
resim(s, 'catallanma_a_b025.png', I(0.4), I(1.25), I(7.3), I(5.75))
maddeler(s, I(7.9), I(1.6), I(5.0), I(5.3), [
    'Periyot katlanmasıyla kaosa geçiş',
    ('alt', '1. katlanma a ≈ 2.49 (makale: 2.491)'),
    ('alt', '2. katlanma a ≈ 2.72 (makale: 2.7234)'),
    'Kaotik bölgede periyodik pencereler',
    [('a ≈ 3.036’da ', {}), ('sınır krizi', {'kalin': True, 'renk': KIRMIZI}),
     (': çeker yok olur, yörünge sonsuza gider', {})],
    [('Bu kesitte en büyük λ₁ = 0.059', {'kalin': True}), (' (a = 2.986, krize çok yakın)', {})],
    [('→ Sadece a artırılarak daha güçlü kaos elde edilemiyor', {'renk': KIRMIZI})],
], boyut=18)
notlar(s, 'Yazarın kesitinde çatallanma diyagramı ve Lyapunov üstelleri burada. Periyot katlanma noktalarını '
          '2.49 ve 2.72 bulдум, makalede 2.491 ve 2.7234; uyumlu. Katlanmalar birikip kaosa giriliyor. a '
          'yaklaşık 3.036\'da sınır krizi oluyor: çeker kendi çekim havzasının sınırına değiyor ve yok oluyor. '
          'Bu kesitte elde edilebilecek en büyük λ1 yaklaşık 0.059. Yani yazarın doğrultusunda kalınca kayda '
          'değer bir artış yok.'.replace('bulдум', 'buldum'))

# ---------------------------------------------------------------- 10 ON TARAMA
s = yeni_slayt('Ön Tarama: Geniş Parametre Bölgesi')
resim(s, 'on_tarama.png', I(0.4), I(1.25), I(8.4), I(4.75))
maddeler(s, I(9.0), I(1.5), I(4.0), I(5.4), [
    '(a) a ∈ [0.5, 8], b ∈ [0.01, 1.5]: 76×75',
    '(b) a ∈ [4, 40], b ∈ [0.005, 0.3]: 73×60',
    'Kaos sadece dar, hilal biçimli bir bantta',
    'Yüksek a’daki ince bantta λ₁ ≤ 0.056',
    [('a ≳ 20: tüm yörüngeler ıraksıyor', {'kalin': True, 'renk': KIRMIZI})],
], boyut=17)
metin_kutusu(s, I(0.5), I(6.2), I(8.3), I(0.7),
             'Gri: ıraksayan yörünge  ·  Beyaz: denge / periyodik  ·  Kesikli: eyer-düğüm eğrisi',
             boyut=14, renk=GRI, hiza=PP_ALIGN.CENTER)
notlar(s, 'Ödevde daha yüksek parametre değerlerine doğru gitmemiz isteniyordu. Önce geniş bir ön tarama yaptım; '
          'a\'yı 40\'a kadar çıkardım. Sonuç: kaos sadece a≈2.6–3.3, b≈0.2–0.38 arasında dar bir hilalde var. '
          'Yüksek a\'da eyer-düğüm eğrisinin altında ince bir bant var ama oradaki λ1 de en fazla 0.056, yani '
          'yazarınkiyle aynı düzeyde. a 20\'yi geçince bütün yörüngeler ıraksıyor. Bu yüzden ayrıntılı taramayı '
          'hilal üzerinde yoğunlaştırdım.')

# ---------------------------------------------------------------- 11 HARITA
s = yeni_slayt('İki Parametreli Lyapunov Haritası', '81 × 51 = 4131 nokta')
resim(s, 'lyapunov_haritasi.png', I(0.3), I(1.2), I(7.9), I(5.8))
maddeler(s, I(8.3), I(1.5), I(4.7), I(5.4), [
    'a ∈ [2.5, 3.3], b ∈ [0.20, 0.40]',
    'Çözünürlük 0.01 × 0.004',
    [('En koyu bölge: ', {'kalin': True}), ('a ≈ 2.95–3.05, b ≈ 0.34–0.36', {})],
    [('→ ', {}), ('Her iki parametre birlikte', {'kalin': True}), (' artırılmalı', {})],
    'Bu bölge eyer-düğüm eğrisinin hemen ötesinde (tek denge noktası tarafı)',
    [('● yazar', {'renk': MAVI, 'kalin': True}), ('     ★ yeni', {'renk': RGBColor(0x1E, 0x9E, 0x3A), 'kalin': True})],
], boyut=18)
notlar(s, 'Bu, çalışmanın ana grafiği. 4131 noktalık bir ızgarada en büyük Lyapunov üstelini hesapladım. Hilal '
          'yukarı doğru eğiliyor ve en koyu, yani en kaotik bölge yazarın noktasının sağ üstünde: a 2.95–3.05, '
          'b 0.34–0.36 civarı. Demek ki iki parametreyi birlikte artırmak gerekiyor. İlginç olan, bu bölgenin '
          'kesikli eyer-düğüm eğrisinin hemen ötesinde olması; yani orada sistemin tek bir denge noktası var.')

# ---------------------------------------------------------------- 12 GECICI KAOS
s = yeni_slayt('Kritik Tespit: Geçici Kaos Tuzağı')
dikdortgen(s, I(0.6), I(1.5), I(6.0), I(2.55), RGBColor(0xFB, 0xE4, 0xDF))
metin_kutusu(s, I(0.85), I(1.6), I(5.6), I(2.4), [
    [('Haritadaki en büyük değer: a = 3.02, b = 0.36', {'kalin': True})],
    [('Kısa hesap: λ₁ ≈ 0.098', {'boyut': 24, 'kalin': True, 'renk': KIRMIZI})],
    [('Ama uzun integrasyonda yörünge ', {}), ('1757–2893', {'kalin': True}),
     (' zaman biriminde çekerden kaçıp ıraksıyor (4 farklı başlangıç koşulu)', {})]],
    boyut=18, aralik=1.2)
maddeler(s, I(0.6), I(4.3), I(6.0), I(2.6), [
    'Sınır krizinin ötesinde çeker değil, kaotik eyer (chaotic saddle) kalır',
    'Harita her noktada sadece 900 birim integre edildiği için kaçış görünmüyor',
    [('Kısa Lyapunov hesabı yanıltıcı!', {'kalin': True, 'renk': KIRMIZI})],
], boyut=17, aralik_pt=6)
dikdortgen(s, I(7.0), I(1.5), I(5.8), I(5.3), ACIK)
metin_kutusu(s, I(7.25), I(1.6), I(5.4), I(0.5), 'Seçim ölçütleri', boyut=20, kalin=True, renk=LACIVERT)
maddeler(s, I(7.25), I(2.2), I(5.4), I(4.5), [
    [('(i) ', {'kalin': True}), ('İki başlangıç koşulundan çıkan yörünge en az ', {}),
     ('10⁵ zaman birimi', {'kalin': True}), (' sınırlı kalmalı', {})],
    [('(ii) ', {'kalin': True}), ('Bunlar arasında λ₁ en büyük olmalı', {})],
    [('(iii) ', {'kalin': True}), ('İzole bir tepe değil, komşularıyla birlikte yüksek λ₁ bölgesi olmalı', {})],
    [('→ b = 0.35 doğrultusunda a ∈ [2.965, 3.010] için 20000 birimlik Lyapunov hesabı', {'renk': GRI})],
], boyut=17, aralik_pt=10)
notlar(s, 'Burada çalışmanın bence en önemli tespiti var. Haritadaki en yüksek değer a=3.02, b=0.36\'da, λ1 '
          'yaklaşık 0.098 görünüyordu. Ama bu noktayı uzun süre integre edince yörünge bir süre kaotik dolaşıp '
          'sonra aniden kaçıyor ve ıraksıyor. Dört başlangıç koşulu için kaçış zamanları 1757 ile 2893 arasında. '
          'Bu geçici kaos: sınır krizinden sonra çeker yerine kaotik bir eyer kalıyor ve yörüngeler içinden sızıyor. '
          'Haritada her nokta 900 birim integre edildiği için bu görünmüyordu. Bu yüzden seçim için üç ölçüt '
          'koydum: 10 üzeri 5 zaman birimi sınırlılık, en büyük λ1 ve bölgesel sağlamlık.')

# ---------------------------------------------------------------- 13 SECIM TABLOSU
s = yeni_slayt('Uzun Süreli Doğrulama: b = 0.35 Doğrultusu', 'T = 20000, sınırlılık ≥ 10⁵')
veri = [['a', 'λ₁', 'λ₂', 'λ₃', 'D_KY'],
        ['2.965', '0.0812', '0.0001', '−0.7354', '2.1106'],
        ['2.970', '0.0795', '0.0001', '−0.7294', '2.1091'],
        ['2.975', '0.0840', '−0.0001', '−0.7325', '2.1145'],
        ['2.980', '0.0879', '0.0000', '−0.7357', '2.1195'],
        ['2.985', '0.0119', '0.0000', '−0.6074', '2.0196'],
        ['2.990', '0.0851', '0.0000', '−0.7199', '2.1182'],
        ['2.995', '0.0894', '0.0000', '−0.7241', '2.1235'],
        ['3.000', '0.0890', '0.0001', '−0.7198', '2.1238'],
        ['3.005', '0.0855', '−0.0001', '−0.7075', '2.1207'],
        ['3.010', '0.0786', '−0.0002', '−0.6868', '2.1142']]
tablo(s, I(0.6), I(1.4), I(7.0), I(5.4), veri, sutun_gen=[1.2, 1.45, 1.45, 1.45, 1.45], boyut=15,
      vurgu_satir=[8])
maddeler(s, I(8.0), I(1.6), I(4.9), I(5.3), [
    'Tüm noktalar 10⁵ birim sınırlı kaldı',
    'λ₁ en yüksek: a ≈ 2.98–3.00',
    'a = 2.985: dar periyodik pencere (λ₁ = 0.012)',
    [('Seçim: ', {'kalin': True}), ('a = 3.00, b = 0.35', {'kalin': True, 'renk': KIRMIZI})],
    ('alt', 'Komşuları da yüksek → küçük sapmaya dayanıklı'),
    ('alt', '4 başlangıç koşulu aynı çekere yerleşti'),
], boyut=18)
notlar(s, 'b=0.35 doğrultusunda on noktayı hem 10 üzeri 5 birim sınırlılık testinden hem de 20000 birimlik '
          'Lyapunov hesabından geçirdim. Hepsi sınırlı kaldı. En yüksek değerler 2.98 ile 3.00 arasında. 2.985\'te '
          'λ1\'in 0.012\'ye düşmesi dar bir periyodik pencere. 2.995 çok az daha yüksek ama fark istatistiksel '
          'dalgalanma düzeyinde; komşuları da yüksek olduğu ve küçük sapmalara dayanıklı olduğu için a=3.00, '
          'b=0.35\'i seçtim. Bu noktada dört farklı başlangıç koşulu aynı çekere yerleşti.')

# ---------------------------------------------------------------- 14 KESITLER
s = yeni_slayt('Yeni Noktanın Çevresi: Tek Parametreli Kesitler')
resim(s, 'catallanma_a_b035.png', I(0.3), I(1.2), I(6.3), I(4.75))
resim(s, 'catallanma_b_a300.png', I(6.75), I(1.2), I(6.3), I(4.75))
metin_kutusu(s, I(0.3), I(5.95), I(6.3), I(1.0), [
    [('b = 0.35, a değişiyor: ', {'kalin': True}),
     ('kaotik bölge daha geniş, λ₁ belirgin biçimde yüksek (en büyük 0.097, a = 2.976)', {})]],
    boyut=15, hiza=PP_ALIGN.CENTER)
metin_kutusu(s, I(6.75), I(5.95), I(6.3), I(1.0), [
    [('a = 3.00, b değişiyor: ', {'kalin': True}),
     ('b ≈ 0.33’ten sonra ikinci kaotik bölge, b ≈ 0.366’da sınır krizi', {})]],
    boyut=15, hiza=PP_ALIGN.CENTER)
notlar(s, 'Seçtiğim noktanın etrafını görmek için iki kesit daha çıkardım. Solda b=0.35 sabitken a\'ya göre: '
          'yine periyot katlanmasıyla kaosa giriliyor ama kaotik bölge daha geniş ve λ1 daha yüksek. Sağda a=3.00 '
          'sabitken b\'ye göre: b 0.21–0.265 arasında yazarın bandının devamı var, sonra ıraksama boşluğu, b 0.33\'ten '
          'sonra ikinci, daha güçlü kaotik bölge ve b≈0.366\'da sınır krizi. b=0.354–0.356\'da λ1≈0.092 bile '
          'bulunuyor ama krize çok yakın olduğu için güvenlik payı bırakıp 0.35\'i tercih ettim.')

# ---------------------------------------------------------------- 15 YENI FAZ
s = yeni_slayt('Yeni Çalışma Noktası: Faz Portreleri', 'a = 3.00, b = 0.35, X₀ = (0.3, 0.2, 0.1)')
resim(s, 'faz_yeni.png', I(0.4), I(1.25), I(7.4), I(5.75))
maddeler(s, I(8.0), I(1.6), I(4.9), I(5.2), [
    'ode45 ile, yazarla aynı başlangıç koşulu',
    'Çeker faz uzayında daha geniş bölge kaplıyor',
    ('alt', 'y’nin alt sınırı −0.49 → −0.67'),
    'İç boşluk kapanmadı, sol alta kaydı',
    'Zaman serisinde genlikler daha düzensiz, negatif salınımlar daha derin',
], boyut=18)
notlar(s, 'Yeni noktadaki faz portreleri. Ödevin istediği x-y, x-z ve 3B görünümler burada; ayrıca y-z de var. '
          'Çeker yazarınkinden daha geniş; özellikle y yönünde alt sınır −0.49\'dan −0.67\'ye inmiş. Ortadaki '
          'boşluk kapanmamış, sol alta kaymış.')

# ---------------------------------------------------------------- 16 KARSILASTIRMA + NEDEN
s = yeni_slayt('İki Çekerin Karşılaştırılması ve Fiziksel Yorum')
resim(s, 'faz_karsilastirma.png', I(0.3), I(1.25), I(7.6), I(4.2))
metin_kutusu(s, I(0.3), I(5.5), I(7.6), I(0.5), [[('Mavi: yazar (a = 2.90, b = 0.25)', {'renk': MAVI, 'kalin': True}),
             ('     Kırmızı: yeni (a = 3.00, b = 0.35)', {'renk': KIRMIZI, 'kalin': True})]],
             boyut=15, hiza=PP_ALIGN.CENTER)
dikdortgen(s, I(8.15), I(1.4), I(4.85), I(5.45), ACIK)
metin_kutusu(s, I(8.35), I(1.5), I(4.5), I(0.5), 'Neden daha güçlü kaos?', boyut=19, kalin=True, renk=LACIVERT)
maddeler(s, I(8.35), I(2.05), I(4.5), I(4.8), [
    'E₂ ve E₃ eyer-düğüm çatallanmasıyla yok oldu',
    [('Geriye bir ', {}), ('“hayalet” (ghost)', {'kalin': True}),
     (' bölge kalır: x_g = −√((b+1)/3a) ≈ −0.387', {})],
    'Yörünge burada yavaşlıyor, sonra E₁ tarafından fırlatılıyor → ek esneme',
    [('Çeker ', {}), ('self-excited', {'kalin': True}), (': E₁’in kararsız özvektörü boyunca başlayan yörünge çekere yerleşiyor', {})],
    'Çekim havzası sınırlı: bazı X₀ ıraksıyor',
], boyut=15, aralik_pt=6)
notlar(s, 'İki çeker üst üste. Neden daha güçlü kaos çıktığına dair yorumum şu: yazarın noktasında yörüngeler '
          'E3 kararsız odağı etrafında dönüyordu. Yeni noktada E2 ile E3 çarpışıp yok olmuş. Geriye, çarpıştıkları '
          'x yaklaşık −0.387 civarında vektör alanının çok yavaşladığı bir hayalet bölge kalıyor; bu bölge çekerin '
          'sol alt kenarına çok yakın. Yörünge burada yavaşlıyor, sonra tek kalan E1 eyer-odağının etkisiyle '
          'dışarı fırlatılıyor; bu ek bir esneme mekanizması. Bu bir tahmin, kesinleşmesi için ek analiz gerekir. '
          'Ayrıca çekerin gizli değil, E1 tarafından uyarılan self-excited bir çeker olduğunu kontrol ettim.')

# ---------------------------------------------------------------- 17 LYAPUNOV TABLO
s = yeni_slayt('Lyapunov Spektrumu Karşılaştırması')
tablo(s, I(0.6), I(1.4), I(6.6), I(5.0), [
    ['Büyüklük', 'Yazar', 'Yeni', 'Değişim'],
    ['λ₁', '0.0521', '0.0885', '+%70'],
    ['λ₂', '0.0003', '0.0001', '≈ 0'],
    ['λ₃', '−0.9111', '−0.7182', '|λ₃| ↓'],
    ['Σλᵢ', '−0.8587', '−0.6296', ''],
    ['⟨∇·f⟩', '−0.8590', '−0.6290', '✓'],
    ['T_λ = 1/λ₁', '19.2', '11.3', '−%41'],
    ['D_KY', '2.0576', '2.1234', '+0.066'],
    ['D₂', '1.855', '2.064', '+0.209'],
    ['Denge nok.', '3', '1', ''],
], sutun_gen=[1.8, 1.6, 1.6, 1.6], boyut=16, vurgu_satir=[1])
resim(s, 'lyapunov_yakinsama.png', I(7.4), I(1.4), I(5.6), I(2.7))
kart(s, I(7.5), I(4.4), I(2.6), I(1.7), 'λ₁ artışı', '%70', 'yazara göre', KIRMIZI)
kart(s, I(10.3), I(4.4), I(2.6), I(1.7), 'Lyapunov zamanı', '19.2 → 11.3', 'zaman birimi', MAVI)
notlar(s, 'Lyapunov spektrumlarının karşılaştırması. En büyük üstel 0.0521\'den 0.0885\'e çıkıyor, yaklaşık yüzde '
          '70 artış. Pratik anlamı şu: başlangıçtaki küçük bir hatanın e katına çıkma süresi, yani Lyapunov zamanı '
          '19.2\'den 11.3\'e iniyor; öngörülebilirlik ufku yüzde 41 kısalıyor. λ2 iki noktada da sıfıra çok yakın, '
          'bu akış sistemleri için beklenen bir durum ve yakınsamanın göstergesi. λ3\'ün mutlak değeri azalmış, '
          'yani hacim daralması da yavaşlamış. Toplamlar ortalama diverjansla uyuşuyor. Sağ üstteki grafikte '
          'üstellerin zamana göre yakınsamasını görüyoruz.')

# ---------------------------------------------------------------- 18 HASSASIYET
s = yeni_slayt('Başlangıç Koşullarına Hassas Bağımlılık')
resim(s, 'hassasiyet.png', I(0.4), I(1.25), I(8.0), I(5.7))
maddeler(s, I(8.6), I(1.6), I(4.4), I(5.3), [
    'İki yörünge arasında yalnızca 10⁻⁸ fark',
    [('t ≈ 193’te', {'kalin': True}), (' uzaklık 0.05’i aşıyor, zaman serileri ayrışıyor', {})],
    'Doyuma kadar uzaklık ≈ 10⁷ kat büyüyor',
    'log-uzaklık eğimi hesaplanan λ₁ ile uyumlu',
    'Kaosun doğrudan, görsel kanıtı',
], boyut=18)
notlar(s, 'Kaosun en doğrudan gösterimi: aralarında sadece 10 üzeri eksi 8 fark olan iki başlangıç koşulu. '
          'Yaklaşık 193 zaman biriminde yörüngeler birbirinden ayrılıyor. Alttaki logaritmik grafikte uzaklığın '
          'eğimi λ1 ile uyumlu. Başlangıçtaki kısa süreli düz kısım, pertürbasyonun en hızlı büyüyen doğrultuya '
          'yerleşmesi için gereken süre.')

# ---------------------------------------------------------------- 19 BOYUTLAR
s = yeni_slayt('Fraktal Boyutlar')
resim(s, 'korelasyon_boyutu.png', I(0.3), I(1.25), I(8.2), I(3.9))
dikdortgen(s, I(0.5), I(5.25), I(7.9), I(1.7), ACIK)
metin_kutusu(s, I(0.7), I(5.28), I(7.6), I(1.65), [
    [('D_KY = j + (λ₁+…+λ_j)/|λ_{j+1}|  →  ', {'font': MATH}),
     ('D_KY = 2 + (λ₁+λ₂)/|λ₃|', {'font': MATH, 'kalin': True, 'renk': LACIVERT})],
    [('Yazar:  2 + (0.0521 + 0.0003) / 0.9111 = 2.058', {'boyut': 15, 'font': MATH, 'renk': MAVI})],
    [('Yeni:    2 + (0.0885 + 0.0001) / 0.7182 = 2.123', {'boyut': 15, 'font': MATH, 'renk': KIRMIZI})]],
    boyut=17, aralik=1.15, dikey=MSO_ANCHOR.MIDDLE)
kart(s, I(8.8), I(1.4), I(4.1), I(1.65), 'Kaplan–Yorke boyutu', '2.058 → 2.123', 'payın artışı + paydanın azalması', KIRMIZI)
kart(s, I(8.8), I(3.25), I(4.1), I(1.65), 'Korelasyon boyutu (GP)', '1.855 → 2.064', 'belirsizlik ≈ ±0.05 / ±0.1', KIRMIZI)
maddeler(s, I(8.8), I(5.1), I(4.2), I(1.9), [
    'Teori: D₂ ≤ D₁ ≤ D_KY ✓',
    'Yeni çekerde katmanlı yapı belirginleşti (D₂ > 2)'], boyut=15, aralik_pt=4)
notlar(s, 'Kaplan–Yorke boyutu için formül bu. Üç boyutlu dağıtıcı kaotik akışta j=2 olduğu için D_KY = 2 + '
          '(λ1+λ2)/|λ3|. Yazarın noktasında 2.058, yeni noktada 2.123. Artışın iki kaynağı var: pay büyüyor, '
          'payda küçülüyor. Korelasyon boyutunu Grassberger–Procaccia ile çekerin geometrisinden doğrudan '
          'hesapladım: log C – log r grafiğinin doğrusal bölgesindeki eğim. Zamanca yakın noktaların yapay '
          'korelasyonunu önlemek için Theiler penceresi kullandım. Yazarda 1.855, yenide 2.064. İkisi de D_KY\'nin '
          'altında, teoriyle uyumlu. Yeni noktada plato daha az düz olduğu için belirsizlik ±0.1 civarı.')


# ================================================================ UYGULAMA
# Sayisal degerler uygulama/matlab/uygulama_calistir.m ciktisindan okunur
import re as _re
U = dict(_re.findall(r'\\newcommand\{\\(\w+)\}\{([^}]*)\}', open(UYG_MAKRO, encoding='utf-8').read()))
YESIL = RGBColor(0x1E, 0x9E, 0x3A)


def ara_bolum(baslik, alt):
    sayac[0] += 1
    s = prs.slides.add_slide(BOS)
    dikdortgen(s, 0, 0, SW, SH, LACIVERT)
    dikdortgen(s, 0, I(4.15), SW, I(0.07), KIRMIZI)
    metin_kutusu(s, I(0.8), I(2.3), I(11.7), I(1.4), baslik, boyut=40, renk=BEYAZ, kalin=True,
                 hiza=PP_ALIGN.CENTER, dikey=MSO_ANCHOR.MIDDLE)
    metin_kutusu(s, I(1.2), I(4.5), I(10.9), I(1.4), alt, boyut=20,
                 renk=RGBColor(0xDD, 0xE5, 0xF0), hiza=PP_ALIGN.CENTER, aralik=1.25)
    return s


def akis_kutusu(slide, x, y, w, h, metin, dolgu, boyut=14):
    dikdortgen(slide, x, y, w, h, dolgu, cizgi=LACIVERT, sekil=MSO_SHAPE.ROUNDED_RECTANGLE)
    metin_kutusu(slide, x, y, w, h, metin, boyut=boyut, hiza=PP_ALIGN.CENTER, dikey=MSO_ANCHOR.MIDDLE,
                 aralik=1.0)


def ok(slide, x1, y1, x2, y2, kesikli=False):
    from pptx.enum.dml import MSO_LINE_DASH_STYLE
    c = slide.shapes.add_connector(1, x1, y1, x2, y2)
    c.line.color.rgb = LACIVERT
    c.line.width = Pt(1.75)
    if kesikli:
        c.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    from lxml import etree
    etree.SubElement(c.line._get_or_add_ln(), '{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd',
                     {'type': 'triangle', 'w': 'med', 'len': 'med'})
    return c


# ---------------------------------------------------------------- U0 ara bolum
ara_bolum('Uygulama: Kaotik Görüntü Şifreleme',
          ['Yeni çalışma noktası (a = 3.00, b = 0.35) ile',
           'Ray–Ghosh sistemi tabanlı görüntü şifreleme'])

# ---------------------------------------------------------------- U1 fikir + akis
s = yeni_slayt('Uygulama: Neden Kaos ile Şifreleme?')
maddeler(s, I(0.6), I(1.4), I(6.0), I(3.3), [
    [('Shannon (1949): ', {'kalin': True}), ('iyi bir şifrede ', {}), ('karıştırma', {'kalin': True}),
     (' ve ', {}), ('yayılma', {'kalin': True}), (' olmalı', {})],
    [('Kaosun özellikleri bunlarla örtüşüyor: ', {}), ('belirlenimci ama rastgele görünür, başlangıç koşuluna hassas', {'kalin': True})],
    [('Parametreler sabit: ', {'kalin': True}), ('a = 3.00, b = 0.35', {})],
    [('Gizli anahtar: ', {'kalin': True}), ('başlangıç koşulu (x₀, y₀, z₀)', {})],
], boyut=17, aralik_pt=7)
dikdortgen(s, I(6.9), I(1.45), I(5.95), I(3.0), ACIK)
metin_kutusu(s, I(7.1), I(1.55), I(5.6), I(2.9), [
    [('Anahtar kutusu (çekim havzası sınırlı!)', {'kalin': True, 'renk': LACIVERT})],
    [('x₀ ∈ [0.25, 0.35],  y₀ ∈ [0.15, 0.25],  z₀ ∈ [0.05, 0.15]', {'font': MATH, 'boyut': 15})],
    [('216 noktalık ızgaranın tamamı 3000 birim sınırlı kaldı', {'boyut': 14, 'renk': GRI})],
    [('Anahtar uzayı: (0.1 / 10⁻¹⁴)³ = 10³⁹ ≈ 2¹²⁹', {'kalin': True, 'renk': KIRMIZI})],
    [('önerilen alt sınır 2¹⁰⁰ (Alvarez & Li, 2006)', {'boyut': 14, 'renk': GRI})]],
    boyut=16, aralik=1.3)
# akis semasi
yA = I(4.95); hK = I(0.95)
akis_kutusu(s, I(0.5), yA, I(1.75), hK, ['Anahtar', '(x₀, y₀, z₀)'], ACIK)
akis_kutusu(s, I(2.65), yA, I(2.3), hK, ['Ray–Ghosh', 'RK4, Tg = 300'], RGBColor(0xDD, 0xEA, 0xF7))
akis_kutusu(s, I(5.35), yA, I(1.7), hK, ['π, k⁽¹⁾, k⁽²⁾'], ACIK, boyut=15)
akis_kutusu(s, I(7.45), yA, I(1.6), hK, ['Karıştırma', '(permütasyon)'], RGBColor(0xFD, 0xEB, 0xD9), boyut=13)
akis_kutusu(s, I(9.35), yA, I(1.5), hK, ['İleri', 'yayılma'], RGBColor(0xFD, 0xEB, 0xD9), boyut=13)
akis_kutusu(s, I(11.15), yA, I(1.65), hK, ['Geri yayılma', '→ şifreli'], RGBColor(0xFB, 0xE4, 0xDF), boyut=13)
orta = yA + hK // 2
for x1, x2 in [(2.25, 2.65), (4.95, 5.35), (7.05, 7.45), (9.05, 9.35), (10.85, 11.15)]:
    ok(s, I(x1), orta, I(x2), orta)
metin_kutusu(s, I(0.5), I(6.1), I(12.3), I(0.5),
             'Görüntü pikselleri önce kaotik permütasyonla yer değiştirir, sonra iki yayılma turuyla anahtar baytlarına bağlanır.',
             boyut=14, renk=GRI, hiza=PP_ALIGN.CENTER)

# ---------------------------------------------------------------- U2 algoritma
s = yeni_slayt('Uygulama: Algoritma')
dikdortgen(s, I(0.6), I(1.4), I(6.0), I(5.4), ACIK)
metin_kutusu(s, I(0.8), I(1.5), I(5.6), I(0.5), '1) Kaotik dizinin üretilmesi', boyut=19, kalin=True, renk=LACIVERT)
maddeler(s, I(0.8), I(2.05), I(5.7), I(4.7), [
    'RK4, h = 0.01; ilk Tg = 300 zaman birimi atılır',
    'Her adımda x, y, z → 3 değer; N piksel için 3N + 2 değer',
    [('Permütasyon: ', {'kalin': True}), ('uᵢ = kesir(|sᵢ|·10¹⁰) sıralanır → π', {})],
    [('Anahtar baytı: ', {'kalin': True}), ('kᵢ = ⌊|sᵢ|·10¹⁴⌋ mod 256', {})],
    'Yörünge çekerden kaçarsa anahtar geçersiz sayılır',
], boyut=16, aralik_pt=8)
metin_kutusu(s, I(7.0), I(1.4), I(5.9), I(0.5), '2) Şifreleme', boyut=19, kalin=True, renk=LACIVERT)
metin_kutusu(s, I(7.0), I(1.95), I(5.9), I(2.4), [
    [('Karıştırma:  ', {'kalin': True}), ('pᵢ = P_{π(i)}', {'font': MATH})],
    [('İleri:  ', {'kalin': True}), ('cᵢ = ((pᵢ + cᵢ₋₁) mod 256) ⊕ k⁽¹⁾ᵢ', {'font': MATH})],
    [('Geri:  ', {'kalin': True}), ('dᵢ = ((cᵢ + dᵢ₊₁) mod 256) ⊕ k⁽²⁾ᵢ', {'font': MATH})]],
    boyut=17, aralik=1.45)
metin_kutusu(s, I(7.0), I(4.25), I(5.9), I(0.5), '3) Çözme (ters sırada)', boyut=19, kalin=True, renk=LACIVERT)
metin_kutusu(s, I(7.0), I(4.8), I(5.9), I(1.2), [
    [('cᵢ = ((dᵢ ⊕ k⁽²⁾ᵢ) − dᵢ₊₁) mod 256', {'font': MATH})],
    [('pᵢ = ((cᵢ ⊕ k⁽¹⁾ᵢ) − cᵢ₋₁) mod 256,   P_{π(i)} = pᵢ', {'font': MATH})]],
    boyut=16, aralik=1.35)
metin_kutusu(s, I(7.0), I(6.05), I(5.9), I(0.8),
             'Toplama + XOR doğrusal olmayan bir zincir oluşturur: tek pikseldeki değişiklik bütün görüntüye yayılır.',
             boyut=14, renk=GRI)

# ---------------------------------------------------------------- U3 goruntuler
s = yeni_slayt('Uygulama: Şifreleme Sonuçları', 'kameraman, 256 × 256, 8 bit gri')
resim(s, 'uyg_goruntuler.png', I(0.4), I(1.35), I(12.5), I(3.75), klasor=UYG_SEKIL)
kart(s, I(0.6), I(5.25), I(3.9), I(1.55), 'Çözme', 'Kayıpsız', 'bit düzeyinde orijinalle aynı', YESIL)
kart(s, I(4.7), I(5.25), I(3.9), I(1.55), 'Yanlış anahtar: x₀ + 10⁻¹⁴', '%' + U['UygYanlisNPCR'], 'piksel farklı → görüntü tamamen bozuk', KIRMIZI)
kart(s, I(8.8), I(5.25), I(3.9), I(1.55), 'Süre (Octave)', U['UygSureSif'] + ' s / ' + U['UygSureCoz'] + ' s',
     'şifreleme / çözme', MAVI)

# ---------------------------------------------------------------- U4 istatistik
s = yeni_slayt('Uygulama: İstatistiksel Analiz')
resim(s, 'uyg_histogram.png', I(0.3), I(1.25), I(6.5), I(2.6), klasor=UYG_SEKIL)
resim(s, 'uyg_korelasyon.png', I(0.3), I(3.95), I(6.5), I(3.05), klasor=UYG_SEKIL)
maddeler(s, I(7.1), I(1.45), I(5.9), I(5.4), [
    [('Histogram: ', {'kalin': True}), ('şifreli görüntüde düzgün', {})],
    ('alt', 'ki-kare = ' + U['UygChiC'] + ' < 293.25 (%5 eşik) ✓   [orijinal: ' + U['UygChiP'] + ']'),
    [('Entropi: ', {'kalin': True}), (U['UygEntC'] + ' bit/piksel', {'kalin': True, 'renk': KIRMIZI}), ('  (ideal 8, orijinal ' + U['UygEntP'] + ')', {})],
    [('Komşu piksel korelasyonu:', {'kalin': True})],
    ('alt', 'orijinal: ' + U['UygKorPy'] + ' / ' + U['UygKorPd'] + ' / ' + U['UygKorPk'] + '  (yatay / dikey / köşegen)'),
    ('alt', 'şifreli: ' + U['UygKorCy'] + ' / ' + U['UygKorCd'] + ' / ' + U['UygKorCk'] + '  → ≈ 0'),
    'Şifreli görüntüden orijinalin istatistiği okunamıyor',
], boyut=17, aralik_pt=8)

# ---------------------------------------------------------------- U5 tablo
s = yeni_slayt('Uygulama: Güvenlik Ölçütleri')
tablo(s, I(0.6), I(1.4), I(7.4), I(4.4), [
    ['Ölçüt', 'İdeal', 'Yeni nokta', 'Yazarın noktası'],
    ['Entropi (bit/piksel)', '8', U['UygEntC'], U['UygYzEnt']],
    ['Ki-kare', '< 293.25', U['UygChiC'], U['UygYzChi']],
    ['Korelasyon (yatay)', '0', U['UygKorCy'], U['UygYzKory']],
    ['Korelasyon (dikey)', '0', U['UygKorCd'], U['UygYzKord']],
    ['NPCR (%)', '99.61', U['UygNPCR'], U['UygYzNPCR']],
    ['UACI (%)', '33.46', U['UygUACI'], U['UygYzUACI']],
    ['Anahtar ayrışma süresi', '–', U['UygAyrYeni'], U['UygAyrYazar']],
], sutun_gen=[2.6, 1.3, 1.7, 1.8], boyut=15, vurgu_satir=[7])
maddeler(s, I(8.3), I(1.45), I(4.7), I(5.5), [
    [('NPCR / UACI: ', {'kalin': True}), ('tek pikseli 1 artırınca şifreli görüntünün ≈ %99.7’si değişiyor', {})],
    [('Anahtar hassasiyeti: ', {'kalin': True}), ('x₀ + 10⁻¹⁴ → NPCR %' + U['UygAnhNPCR'], {})],
    [('İstatistikler iki noktada da ideale yakın; ', {}), ('asıl fark anahtar ayrışma süresinde', {'kalin': True, 'renk': KIRMIZI})],
    [('Sınırlama: ', {'kalin': True}), ('akademik örnek; aynı anahtar aynı diziyi üretir → seçilmiş düz metin saldırısına açık olabilir', {'renk': GRI})],
], boyut=16, aralik_pt=9)

# ---------------------------------------------------------------- U6 ayrisma
s = yeni_slayt('Yeni Çalışma Noktasının Uygulamadaki Katkısı')
resim(s, 'uyg_ayrisma.png', I(0.3), I(1.25), I(8.2), I(4.4), klasor=UYG_SEKIL)
kart(s, I(8.75), I(1.4), I(4.15), I(1.6), '10⁻¹⁰ → 10⁻² ayrışma süresi', U['UygAyrYazar'] + ' → ' + U['UygAyrYeni'],
     'zaman birimi (yazar → yeni)', KIRMIZI)
kart(s, I(8.75), I(3.2), I(4.15), I(1.6), 'Kısalma', '≈ %38', 'Lyapunov zamanındaki %41 ile uyumlu', KIRMIZI)
maddeler(s, I(0.6), I(5.8), I(12.3), I(1.2), [
    [('Seçilen geçiş süresi Tg = 300: ', {'kalin': True}),
     ('yeni noktada yakın anahtarlar dizi üretilmeden önce tamamen ayrışmış oluyor; yazarın noktasında bu süre yetmiyor (≈ 1.6 kat uzun olmalı)', {})],
], boyut=16)
metin_kutusu(s, I(8.75), I(5.0), I(4.15), I(0.7), '→ “Daha güçlü kaos” bulgusunun somut karşılığı',
             boyut=15, kalin=True, renk=LACIVERT)

# ---------------------------------------------------------------- 20 SONUC
s = yeni_slayt('Sonuçlar')
kart(s, I(0.6), I(1.4), I(3.9), I(1.65), 'Yeni çalışma noktası', 'a = 3.00, b = 0.35', 'yazar: a = 2.90, b = 0.25', KIRMIZI)
kart(s, I(4.7), I(1.4), I(3.9), I(1.65), 'En büyük Lyapunov üsteli', '0.0521 → 0.0885', '≈ %70 artış', KIRMIZI)
kart(s, I(8.8), I(1.4), I(3.9), I(1.65), 'Boyutlar: D_KY / D₂', '2.123 / 2.064', 'yazar: 2.058 / 1.855', KIRMIZI)
maddeler(s, I(0.6), I(3.35), I(12.2), I(3.6), [
    'Denge noktaları kübik a x³ − (b+1) x − b = 0 ile belirleniyor; a_c(b) eğrisinin ötesinde tek denge noktası',
    'Yazarın çekeri, periyot katlanma değerleri ve sınır krizi yeniden üretildi → kodlar doğrulandı',
    'Kaotik bölge dar bir hilal; en güçlü kaos iki parametre birlikte artırılınca, eyer-düğüm eğrisinin hemen ötesinde',
    [('Kısa Lyapunov hesabı geçici kaosu “güçlü kaos” gibi gösterebiliyor → ', {}),
     ('uzun süreli sınırlılık testi şart', {'kalin': True})],
    [('“Daha yüksek parametre” yönünün bir sınırı var: ', {}), ('a ≳ 20’de tüm yörüngeler ıraksıyor', {'kalin': True})],
    [('Uygulama: ', {'kalin': True}), ('görüntü şifreleme; entropi ' + U['UygEntC'] + ', NPCR %' + U['UygNPCR'] +
     ', yakın anahtarlar %38 daha hızlı ayrışıyor', {})],
    [('Devam: ', {'kalin': True}), ('D₂’nin gömme (embedding) ile doğrulanması, hayalet bölge analizi, şifrenin kriptanalizi', {'renk': GRI})],
], boyut=16, aralik_pt=6)
notlar(s, 'Özetle: Denge noktalarının yapısını analitik olarak çıkardım, yazarın sonuçlarını yeniden üreterek '
          'kodlarımı doğruladım. 4131 noktalık harita kaotik bölgenin dar bir hilal olduğunu ve en güçlü kaosun iki '
          'parametre birlikte artırıldığında elde edildiğini gösterdi. Kısa hesapların geçici kaosu güçlü kaos gibi '
          'gösterebildiğini tespit edip uzun süreli sınırlılık testini seçim ölçütüne ekledim. Seçtiğim a=3.00, '
          'b=0.35 noktasında λ1 yaklaşık yüzde 70 arttı, boyutlar da yükseldi. Ayrıca daha yüksek parametre '
          'yönünde gitmenin bir sınırı olduğunu da gösterdim.')

# ---------------------------------------------------------------- 21 TESEKKUR
sayac[0] += 1
s = prs.slides.add_slide(BOS)
dikdortgen(s, 0, 0, SW, SH, LACIVERT)
dikdortgen(s, 0, I(4.3), SW, I(0.07), KIRMIZI)
metin_kutusu(s, I(0.8), I(2.0), I(11.7), I(1.3), 'Teşekkürler', boyut=54, renk=BEYAZ, kalin=True,
             hiza=PP_ALIGN.CENTER)
metin_kutusu(s, I(0.8), I(3.25), I(11.7), I(0.8), 'Sorularınız?', boyut=28,
             renk=RGBColor(0xDD, 0xE5, 0xF0), hiza=PP_ALIGN.CENTER)
metin_kutusu(s, I(0.8), I(4.8), I(11.7), I(1.4),
             ['Kodlar, rapor ve uygulama: github.com/Salimhankizilirmak/Kaotik',
              'Salimhan KIZILIRMAK · 260413017'],
             boyut=18, renk=RGBColor(0xB8, 0xC7, 0xDB), hiza=PP_ALIGN.CENTER, aralik=1.4)
notlar(s, 'Dinlediğiniz için teşekkür ederim. Sorularınız varsa cevaplamaya hazırım. Tüm kodlar ve rapor GitHub '
          'deposunda; run_all.m çalıştırılınca bütün şekiller ve sayılar yeniden üretiliyor.')

prs.save(CIKTI)
print('Kaydedildi:', CIKTI, '-', len(prs.slides), 'slayt')
