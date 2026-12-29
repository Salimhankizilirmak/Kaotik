function [perm, k1, k2, c0] = kaotik_anahtar_dizisi(anahtar, N)
% KAOTIK_ANAHTAR_DIZISI  Ray-Ghosh sisteminden sifreleme icin anahtar dizileri uretir
%
%   [perm, k1, k2, c0] = kaotik_anahtar_dizisi(anahtar, N)
%
%   anahtar : yapi (struct)
%       .a, .b       sistem parametreleri (varsayilan 3.00 ve 0.35)
%       .x0,.y0,.z0  baslangic kosulu (gizli anahtar)
%       .gecis       atilacak gecis suresi (zaman birimi)
%       .h           RK4 adim boyu
%   N       : sifrelenecek bayt (piksel) sayisi
%
%   perm : 1..N permutasyonu (karistirma asamasi)
%   k1,k2: N x 1 anahtar baytlari (iki yayilma turu icin, 0..255)
%   c0   : 1 x 2 baslangic baytlari
%
% Yorunge RK4 ile integre edilir. Her adimda x, y ve z degerlerinin
% ondalik kisimlarinin alt basamaklari kullanilir. Kaotik sistemde iki
% yakin anahtarin yorungeleri gecis suresi boyunca ustel olarak ayrisir.

a = anahtar.a; b = anahtar.b; h = anahtar.h;
X = [anahtar.x0 anahtar.y0 anahtar.z0];

% 1) Gecis: yorunge cekere yerlessin ve yakin anahtarlar ayrissin
nGecis = round(anahtar.gecis / h);
for n = 1:nGecis
    X = rg_rk4_adim(X, [], a, b, h);
    if mod(n, 1000) == 0 && any(abs(X) > 50 | ~isfinite(X))
        error('Gecersiz anahtar: yorunge cekerden kacti (t = %.1f).', n*h);
    end
end

% 2) Kaotik diziyi uret: her adim 3 deger verir
gereken = 3*N + 2;
nAdim = ceil(gereken / 3);
S = zeros(nAdim, 3);
for n = 1:nAdim
    X = rg_rk4_adim(X, [], a, b, h);
    S(n, :) = X;
end
if any(abs(S(:)) > 50 | ~isfinite(S(:)))
    error('Gecersiz anahtar: yorunge cekerden kacti.');
end
s = reshape(S.', [], 1);          % x1 y1 z1 x2 y2 z2 ...
s = s(1:gereken);

% 3) Permutasyon: ilk N degerin ondalik kismina gore siralama
u = mod(abs(s(1:N)) * 1e10, 1);
[~, perm] = sort(u);

% 4) Anahtar baytlari: alt basamaklardan 0..255 araliginda tam sayi
bayt = mod(floor(abs(s(N+1:end)) * 1e14), 256);
k1 = bayt(1:N);
k2 = bayt(N+1:2*N);
c0 = bayt(2*N+1:2*N+2).';
end
