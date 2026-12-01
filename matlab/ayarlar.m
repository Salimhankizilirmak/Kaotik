% AYARLAR  Tum betiklerde ortak kullanilan sabitler

% Yazarin (Ray & Ghosh, 2020) calisma noktasi
a0 = 2.90;  b0 = 0.25;
% Bu calismada parametre taramasiyla bulunan yeni calisma noktasi
a1 = 3.00;  b1 = 0.35;
% Baslangic kosulu (makaledekiyle ayni)
X0 = [0.3 0.2 0.1];

renkYazar = [0.00 0.45 0.74];
renkYeni  = [0.85 0.20 0.10];

sekilKlasoru = fullfile('..', 'rapor', 'sekiller');
sonucKlasoru = fullfile('..', 'sonuclar');
if ~exist(sekilKlasoru, 'dir'), mkdir(sekilKlasoru); end
if ~exist(sonucKlasoru, 'dir'), mkdir(sonucKlasoru); end

set(0, 'defaultaxesfontsize', 10);
set(0, 'defaulttextfontsize', 10);
set(0, 'defaultaxestitlefontweight', 'normal');
set(0, 'defaultlinelinewidth', 0.8);

odeAyar = odeset('RelTol', 1e-9, 'AbsTol', 1e-11, 'MaxStep', 0.05);
