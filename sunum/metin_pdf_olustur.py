# -*- coding: utf-8 -*-
"""sunum_metni.py'deki konusma metninden yazdirilabilir LaTeX dosyasi uretir."""
import os
from sunum_metni import METIN

BURASI = os.path.dirname(os.path.abspath(__file__))
CIKTI = os.path.join(BURASI, 'konusma_metni.tex')


def kacir(s):
    for a, b in [('&', r'\&'), ('%', r'\%'), ('#', r'\#'), ('_', r'\_'), ('≈', r'$\approx$')]:
        s = s.replace(a, b)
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
{\small\color{gri} Her slaytta önce gri kutudaki ``ne göstereceğini'' oku, sonra metni kendi cümlelerinle söyle. Ezberlemene gerek yok; ana fikirleri ve sayıları bilmen yeterli. Aynı metin PowerPoint dosyasındaki konuşmacı notlarında da var.}
'''
govde = []
for no, (baslik, sure, goster, metin) in enumerate(METIN, 1):
    paragraflar = '\n\n'.join(kacir(p) for p in metin.split('\n\n'))
    govde.append(
        r'\begin{tcolorbox}[enhanced,breakable,colback=white,colframe=lacivert,boxrule=0.6pt,arc=2pt,'
        r'left=8pt,right=8pt,top=6pt,bottom=6pt,before upper={\setlength{\parskip}{6pt}},'
        r'title={\bfseries Slayt %d · %s \hfill %s},fonttitle=\normalsize]' % (no, kacir(baslik), sure) + '\n'
        r'{\small\color{gri}\textit{Göster: %s}}' % kacir(goster) + '\n\n'
        + paragraflar + '\n'
        r'\end{tcolorbox}' + '\n')
open(CIKTI, 'w', encoding='utf-8').write(bas + '\n'.join(govde) + '\n\\end{document}\n')
print('Yazildi:', CIKTI)
