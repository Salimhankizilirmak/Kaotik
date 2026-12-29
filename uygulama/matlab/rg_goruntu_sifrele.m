function C = rg_goruntu_sifrele(P, anahtar)
% RG_GORUNTU_SIFRELE  Ray-Ghosh kaotik sistemi ile goruntu sifreleme
%
%   C = rg_goruntu_sifrele(P, anahtar)
%
%   P       : uint8 goruntu (gri ya da renkli, herhangi bir boyut)
%   anahtar : varsayilan_anahtar() ile olusturulan yapi
%   C       : P ile ayni boyutta sifreli uint8 goruntu
%
% Iki asamali sema (karistirma + yayilma):
%   1) Karistirma : pikseller kaotik permutasyon ile yer degistirir.
%   2) Yayilma    : ileri ve geri iki tur; her piksel bir onceki sifreli
%                   piksele eklenir (mod 256) ve anahtar baytiyla XOR'lanir.
%                   Boylece tek bir pikseldeki degisiklik butun sifreli
%                   goruntuye yayilir.

p = double(P(:));
N = numel(p);
[perm, k1, k2, c0] = kaotik_anahtar_dizisi(anahtar, N);

% 1) Karistirma
p = p(perm);

% 2a) Ileri yayilma: c(i) = ((p(i) + c(i-1)) mod 256) XOR k1(i)
c = zeros(N, 1);
onceki = c0(1);
for i = 1:N
    c(i) = bitxor(mod(p(i) + onceki, 256), k1(i));
    onceki = c(i);
end

% 2b) Geri yayilma: d(i) = ((c(i) + d(i+1)) mod 256) XOR k2(i)
d = zeros(N, 1);
sonraki = c0(2);
for i = N:-1:1
    d(i) = bitxor(mod(c(i) + sonraki, 256), k2(i));
    sonraki = d(i);
end

C = reshape(uint8(d), size(P));
end
