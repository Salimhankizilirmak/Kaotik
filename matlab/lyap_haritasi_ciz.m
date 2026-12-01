function lyap_haritasi_ciz(av, bv, L1, lmax)
% LYAP_HARITASI_CIZ  lambda1 haritasini RGB goruntu olarak cizer.
%   lambda1 <= 0 (denge / periyodik) : beyaz
%   iraksayan yorunge (NaN)          : gri
%   0 < lambda1 <= lmax              : beyaz-sari-kirmizi-siyah renk skalasi
if nargin < 4, lmax = 0.1; end
cm = flipud(hot(256));
G = L1; G(G < 0) = 0; G(G > lmax) = lmax;
idx = 1 + round(255 * G / lmax);
idx(~isfinite(L1)) = 1;
R = reshape(cm(idx, 1), size(L1));
Gr = reshape(cm(idx, 2), size(L1));
B = reshape(cm(idx, 3), size(L1));
gri = ~isfinite(L1);
R(gri) = 0.78; Gr(gri) = 0.78; B(gri) = 0.80;
image(av, bv, cat(3, R, Gr, B)); set(gca, 'ydir', 'normal'); hold on;
colormap(cm); caxis([0 lmax]);
end
