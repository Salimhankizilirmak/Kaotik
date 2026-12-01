function [L, Lgecmis, tgecmis] = lyapunov_spektrumu(a, b, X0, T, Tgecis, h, nGS)
% LYAPUNOV_SPEKTRUMU  Benettin / Wolf yontemi ile Lyapunov ussu spektrumu
%
%   [L, Lgecmis, tgecmis] = lyapunov_spektrumu(a, b, X0, T, Tgecis, h, nGS)
%
%   a, b    : skaler ya da ayni boyutlu vektorler (parametre taramasi icin)
%   X0      : 1x3 baslangic kosulu
%   T       : ortalama alinan sure,  Tgecis : atilan gecis suresi
%   h       : RK4 adim boyu,         nGS    : kac adimda bir Gram-Schmidt
%
%   L       : N x 3, buyukten kucuge siralanmis Lyapunov usleri
%             (yorunge iraksarsa NaN)
%   Lgecmis : yakinsama gecmisi (yalnizca N = 1 iken doldurulur)
%
% Teget vektorler her nGS adimda Gram-Schmidt ile ortonormallestirilir,
% uzama oranlarinin logaritmalari toplanir ve toplam sureye bolunur.

if nargin < 6 || isempty(h),   h = 0.01; end
if nargin < 7 || isempty(nGS), nGS = 10; end

a = a(:); b = b(:);
N = numel(a);
X = repmat(X0(:).', N, 1);
V = repmat([1 0 0 0 1 0 0 0 1], N, 1);
S = zeros(N, 3);
sinir = 1e3;

% --- gecis bolgesi (ortalamaya katilmaz)
nTr = round(Tgecis/h);
for n = 1:nTr
    [X, V] = rg_rk4_adim(X, V, a, b, h);
    if mod(n, nGS) == 0
        [V, ~] = gram_schmidt(V);
    end
end

% --- olcum bolgesi
nT = round(T/h);
kayitAdim = max(1, round(nT/400));
Lgecmis = []; tgecmis = [];
if N == 1
    Lgecmis = zeros(floor(nT/(nGS*kayitAdim)) + 1, 3);
    tgecmis = zeros(size(Lgecmis,1), 1);
end
sayac = 0;
for n = 1:nT
    [X, V] = rg_rk4_adim(X, V, a, b, h);
    if mod(n, nGS) == 0
        [V, nrm] = gram_schmidt(V);
        S = S + log(nrm);
        if N == 1 && mod(n/nGS, kayitAdim) == 0
            sayac = sayac + 1;
            tgecmis(sayac) = n*h;
            Lgecmis(sayac,:) = S/(n*h);
        end
    end
    if mod(n, 1000) == 0          % iraksayan yorungeleri dondur
        kac = any(abs(X) > sinir, 2) | any(~isfinite(X), 2);
        X(kac,:) = 0; V(kac,:) = 0;  S(kac,:) = NaN;
    end
end
L = S/(nT*h);
if N == 1
    Lgecmis = Lgecmis(1:sayac,:); tgecmis = tgecmis(1:sayac);
end
end

function [V, nrm] = gram_schmidt(V)
v1 = V(:,1:3); v2 = V(:,4:6); v3 = V(:,7:9);
n1 = sqrt(sum(v1.^2, 2));  v1 = v1 ./ n1;
v2 = v2 - sum(v2.*v1, 2) .* v1;
n2 = sqrt(sum(v2.^2, 2));  v2 = v2 ./ n2;
v3 = v3 - sum(v3.*v1, 2) .* v1 - sum(v3.*v2, 2) .* v2;
n3 = sqrt(sum(v3.^2, 2));  v3 = v3 ./ n3;
V = [v1 v2 v3];
nrm = [n1 n2 n3];
nrm(~isfinite(nrm) | nrm == 0) = 1;   % iraksamis satirlar zaten NaN
end
