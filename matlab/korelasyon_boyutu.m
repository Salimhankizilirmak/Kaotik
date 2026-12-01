function [D2, r, C, uygun] = korelasyon_boyutu(Y, rmin, rmax, theiler, nr)
% KORELASYON_BOYUTU  Grassberger-Procaccia korelasyon boyutu
%
%   Y       : M x 3 cekerden esit aralikli ornekler
%   rmin, rmax : dogrusal (olcekleme) bolgesinin sinirlari
%   theiler : zamanca bu kadar yakin ornek ciftleri sayilmaz
%   nr      : log-esit aralikli yaricap sayisi
%
%   C(r) = 2/(Np) * sum_{i<j, |i-j|>w} H(r - ||Y_i - Y_j||)
%   D2   = d log C / d log r   (olcekleme bolgesinde en kucuk kareler)

if nargin < 4, theiler = 10; end
if nargin < 5, nr = 40; end
M = size(Y, 1);
r = logspace(log10(rmin)-0.7, log10(rmax)+0.7, nr);
kenar = [0, r];
sayim = zeros(1, nr);
Np = 0;
for i = 1:(M - theiler - 1)
    d = sqrt(sum((Y(i+theiler+1:end,:) - Y(i,:)).^2, 2));
    Np = Np + numel(d);
    hc = histc(d, kenar);
    sayim = sayim + hc(1:nr).';
end
C = cumsum(sayim) / Np;
uygun = (r >= rmin) & (r <= rmax) & (C > 0);
p = polyfit(log10(r(uygun)), log10(C(uygun)), 1);
D2 = p(1);
end
