# -*- coding: utf-8 -*-
"""sunum_metni.py'deki konusma metninden yazdirilabilir LaTeX dosyasi uretir."""
import os
import re
from sunum_metni import METIN
try:  # sorular dosyasi yalnizca yerelde tutulur
    from sunum_sorulari import SORULAR
except ImportError:
    SORULAR = None

BURASI = os.path.dirname(os.path.abspath(__file__))
CIKTI = os.path.join(BURASI, 'konusma_metni.tex')


_UST = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-'))


def kacir(s):
    for a, b in [('&', r'\&'), ('%', r'\%'), ('#', r'\#'), ('_', r'\_'), ('≈', r'$\approx$'),
                 ('λ', r'$\lambda$'), ('ε', r'$\varepsilon$'), ('→', r'$\to$'), ('√', r'$\surd$'),
                 ('±', r'$\pm$'), ('≤', r'$\le$'), ('·', r'$\cdot$'), ('⟨', r'$\langle$'),
                 ('⟩', r'$\rangle$'), ('−', r'$-$'), ('ẋ', r'$\dot{x}$'), ('ẏ', r'$\dot{y}$')]:
        s = s.replace(a, b)
    # ust simge dizileri: 10⁻⁸ -> 10$^{-8}$
    s = re.sub('[%s]+' % ''.join(_UST), lambda m: '$^{%s}$' % ''.join(_UST[c] for c in m.group()), s)
    return s


bas = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[turkish]{babel}
\usepackage{mathptmx}
\usepackage[a4paper,margin=2.2cm]{geometry}
\usepackage{xcolor}
\usepackage[most]{tcolorbox}
\usepackage{microtype}
\AtBeginDocument{\shorthandoff{=}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{7pt}
\linespread{1.15}
\definecolor{lacivert}{HTML}{142B4C}
\definecolor{kirmizi}{HTML}{D9331A}
\definecolor{gri}{HTML}{5A6370}
\definecolor{acik}{HTML}{F2F4F7}
\begin{document}
\begin{center}
{\Large\bfseries\color{lacivert} Sunum Konuşma Metni}\\[3pt]
Ray--Ghosh Kaotik Sisteminin Analizi ve Parametre Taraması ile Daha Güçlü Kaotik Çalışma Noktasının Belirlenmesi\\[2pt]
{\color{gri} Salimhan Kızılırmak · 260413017 · Toplam süre yaklaşık 15 dakika}
\end{center}
\vspace{4pt}
{\small\color{gri} Her slaytta önce gri kutudaki ``ne göstereceğini'' oku, sonra metni kendi cümlelerinle söyle. Ezberlemene gerek yok; ana fikirleri ve sayıları bilmen yeterli. Aynı metin PowerPoint dosyasındaki konuşmacı notlarında da var. Her slaytın altında, o slaytta hocanın sorabileceği sorular ve kısa cevapları bulunuyor.}
'''


def soru_blogu(no):
    if not SORULAR:
        return ''
    satirlar = [r'\par\smallskip{\color{lacivert}\rule{\linewidth}{0.4pt}}\par',
                r'{\color{kirmizi}\bfseries Bu slaytta sorulabilecek sorular}\par']
    for soru, cevap in SORULAR[no - 1]:
        satirlar.append(r'\textbf{S: %s}\\ \textit{C:} %s\par' % (kacir(soru), kacir(cevap)))
    return '\n'.join(satirlar) + '\n'


govde = []
for no, (baslik, sure, goster, metin) in enumerate(METIN, 1):
    paragraflar = '\n\n'.join(kacir(p) for p in metin.split('\n\n'))
    govde.append(
        r'\begin{tcolorbox}[enhanced,breakable,colback=white,colframe=lacivert,boxrule=0.6pt,arc=2pt,'
        r'left=8pt,right=8pt,top=6pt,bottom=6pt,before upper={\setlength{\parskip}{6pt}},'
        r'title={\bfseries Slayt %d · %s \hfill %s},fonttitle=\normalsize]' % (no, kacir(baslik), sure) + '\n'
        r'{\small\color{gri}\textit{Göster: %s}}' % kacir(goster) + '\n\n'
        + paragraflar + '\n'
        + soru_blogu(no) +
        r'\end{tcolorbox}' + '\n')
open(CIKTI, 'w', encoding='utf-8').write(bas + '\n'.join(govde) + '\n\\end{document}\n')
print('Yazildi:', CIKTI)
