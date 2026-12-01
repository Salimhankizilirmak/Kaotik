function tk = sinirli_kalma_suresi(a, b, X0, Tmax, h)
% SINIRLI_KALMA_SURESI  Yorungenin |x| > 50 olana kadar gecen sure
% Satir satir farkli (a,b) ve/veya baslangic kosulu verilebilir.
%   a, b : N x 1,  X0 : N x 3 (ya da 1 x 3)
% Tmax boyunca kacmayan yorungeler icin tk = Tmax dondurulur.
if nargin < 5, h = 0.01; end
a = a(:); b = b(:); N = max(numel(a), size(X0,1));
if numel(a) == 1, a = a*ones(N,1); end
if numel(b) == 1, b = b*ones(N,1); end
X = X0; if size(X,1) == 1, X = repmat(X, N, 1); end
tk = Tmax*ones(N,1); aktif = true(N,1);
for n = 1:round(Tmax/h)
    X = rg_rk4_adim(X, [], a, b, h);
    if mod(n, 100) == 0
        kac = aktif & (any(abs(X) > 50, 2) | any(~isfinite(X), 2));
        if any(kac)
            tk(kac) = n*h; aktif(kac) = false; X(kac,:) = 0;
        end
        if ~any(aktif), break; end
    end
end
end
