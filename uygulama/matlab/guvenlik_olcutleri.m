function o = guvenlik_olcutleri(P, C)
% GUVENLIK_OLCUTLERI  Goruntu sifrelemede kullanilan standart istatistik olcutler
%
%   o = guvenlik_olcutleri(P, C)   (P: orijinal, C: sifreli; ikisi de uint8)
%
%   o.entropiP, o.entropiC : Shannon entropisi (bit/piksel, ideal 8)
%   o.kiKareP,  o.kiKareC  : histogram duzgunlugu icin ki-kare degeri
%                            (255 serbestlik derecesi, %5 esik 293.25)
%   o.korP, o.korC         : [yatay dikey kosegen] komsu piksel korelasyonu

o.entropiP = entropi(P);
o.entropiC = entropi(C);
o.kiKareP  = ki_kare(P);
o.kiKareC  = ki_kare(C);
o.korP = komsu_korelasyon(P);
o.korC = komsu_korelasyon(C);
end

function H = entropi(I)
n = accumarray(double(I(:)) + 1, 1, [256 1]);
p = n / sum(n);
p = p(p > 0);
H = -sum(p .* log2(p));
end

function k = ki_kare(I)
n = accumarray(double(I(:)) + 1, 1, [256 1]);
e = numel(I) / 256;
k = sum((n - e).^2 / e);
end

function r = komsu_korelasyon(I)
I = double(I(:, :, 1));
r = zeros(1, 3);
c = corrcoef(reshape(I(:, 1:end-1), [], 1), reshape(I(:, 2:end), [], 1));       r(1) = c(1, 2);
c = corrcoef(reshape(I(1:end-1, :), [], 1), reshape(I(2:end, :), [], 1));       r(2) = c(1, 2);
c = corrcoef(reshape(I(1:end-1, 1:end-1), [], 1), reshape(I(2:end, 2:end), [], 1)); r(3) = c(1, 2);
end
