function [E, ozdeger] = denge_noktalari(a, b, yazdir)
% DENGE_NOKTALARI  Denge noktalari ve Jacobian ozdegerleri
%
% Denge kosulu: -x+y+z=0, xy-z=0, -axz+y+b=0
%  => y = x/(1+x),  z = x^2/(1+x)  ve  a x^3 - (b+1) x - b = 0
%
% Cikis:
%   E       : her satiri bir denge noktasi [x y z]
%   ozdeger : her satiri ilgili noktanin ozdegerleri (3 kompleks sayi)

if nargin < 3, yazdir = true; end

r  = roots([a 0 -(b+1) -b]);
r  = real(r(abs(imag(r)) < 1e-10));     % yalnizca reel kokler
r  = sort(r, 'descend');
if numel(r) == 3
    r = r([1 3 2]);   % makaledeki siralama: x1* (pozitif), x2* (en negatif), x3* (orta)
end
r  = r(abs(1 + r) > 1e-12);             % x = -1 tekilligi (pratikte olusmaz)

E = zeros(numel(r), 3);
ozdeger = zeros(numel(r), 3);
for k = 1:numel(r)
    x = r(k);
    E(k,:) = [x, x/(1+x), x^2/(1+x)];
    lam = eig(rg_jakobiyen(E(k,:), a));
    [~, s] = sort(real(lam), 'descend');
    ozdeger(k,:) = lam(s).';
end

if yazdir
    fprintf('\n a = %.4f, b = %.4f  icin %d adet denge noktasi\n', a, b, numel(r));
    fprintf(' Ayrisim egrisi a_c = 4(b+1)^3/(27 b^2) = %.4f\n', 4*(b+1)^3/(27*b^2));
    for k = 1:numel(r)
        fprintf('  E%d = (%8.4f, %8.4f, %8.4f)   ozdegerler: ', k, E(k,:));
        for m = 1:3
            if abs(imag(ozdeger(k,m))) > 1e-10
                fprintf('%8.4f%+8.4fi  ', real(ozdeger(k,m)), imag(ozdeger(k,m)));
            else
                fprintf('%8.4f          ', real(ozdeger(k,m)));
            end
        end
        fprintf('\n');
    end
end
end
