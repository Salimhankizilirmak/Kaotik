function [M, sayi] = yerel_maksimumlar(a, b, X0, T, Tgecis, h, kmax)
% YEREL_MAKSIMUMLAR  Catallanma diyagrami icin x(t)'nin yerel maksimumlari
%
% a, b vektor olabilir; her parametre degeri icin en fazla kmax tepe
% saklanir. M(i,1:sayi(i)) i. parametrenin x_max degerleridir.

if nargin < 7, kmax = 400; end
a = a(:); b = b(:); N = numel(a);
X  = repmat(X0(:).', N, 1);
for n = 1:round(Tgecis/h)
    X = rg_rk4_adim(X, [], a, b, h);
end
M = NaN(N, kmax); sayi = zeros(N, 1);
x2 = X(:,1);
X = rg_rk4_adim(X, [], a, b, h); x1 = X(:,1);
for n = 1:round(T/h)
    X  = rg_rk4_adim(X, [], a, b, h);
    x0 = X(:,1);
    tepe = (x1 > x2) & (x1 >= x0) & (sayi < kmax) & isfinite(x1) & abs(x1) < 1e3;
    if any(tepe)
        idx = find(tepe);
        sayi(idx) = sayi(idx) + 1;
        % parabolik interpolasyon ile tepe degerini iyilestir
        pay  = (x2(idx) - x0(idx)).^2;
        payd = 8*(x2(idx) - 2*x1(idx) + x0(idx));
        tepeDeger = x1(idx) - pay ./ payd;
        M(sub2ind(size(M), idx, sayi(idx))) = tepeDeger;
    end
    x2 = x1; x1 = x0;
    if mod(n, 1000) == 0
        kac = any(abs(X) > 1e3, 2) | any(~isfinite(X), 2);
        X(kac,:) = 0;  M(kac,:) = NaN;  sayi(kac) = kmax;
    end
end
end
