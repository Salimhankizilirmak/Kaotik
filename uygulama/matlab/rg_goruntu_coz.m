function P = rg_goruntu_coz(C, anahtar)
% RG_GORUNTU_COZ  rg_goruntu_sifrele ile sifrelenen goruntuyu cozer
%
%   P = rg_goruntu_coz(C, anahtar)
%
% Sifrelemedeki adimlar ters sirada uygulanir. Sifreli baytlarin tamami
% bilindigi icin cozme islemi dongu gerektirmez (vektorel yapilir).

d = double(C(:));
N = numel(d);
[perm, k1, k2, c0] = kaotik_anahtar_dizisi(anahtar, N);

% Geri yayilmanin tersi: c(i) = ((d(i) XOR k2(i)) - d(i+1)) mod 256
dSonraki = [d(2:end); c0(2)];
c = mod(bitxor(d, k2) - dSonraki, 256);

% Ileri yayilmanin tersi: p(i) = ((c(i) XOR k1(i)) - c(i-1)) mod 256
cOnceki = [c0(1); c(1:end-1)];
p = mod(bitxor(c, k1) - cOnceki, 256);

% Karistirmanin tersi
q = zeros(N, 1);
q(perm) = p;

P = reshape(uint8(q), size(C));
end
