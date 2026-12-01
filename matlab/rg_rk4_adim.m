function [X, V] = rg_rk4_adim(X, V, a, b, h)
% RG_RK4_ADIM  Sistem + varyasyonel (teget) denklemler icin tek RK4 adimi
%
% Vektorel calisir: her satir ayri bir parametre ciftine karsilik gelir.
%   X : N x 3      durum [x y z]
%   V : N x 9      uc teget vektor [v1(1:3) v2(1:3) v3(1:3)]
%   a,b : N x 1    parametreler
% V bos ([]) verilirse yalnizca sistem integre edilir.

if isempty(V)
    k1 = f(X, a, b);
    k2 = f(X + 0.5*h*k1, a, b);
    k3 = f(X + 0.5*h*k2, a, b);
    k4 = f(X + h*k3, a, b);
    X  = X + (h/6)*(k1 + 2*k2 + 2*k3 + k4);
    return
end

[k1, l1] = fv(X,            V,            a, b);
[k2, l2] = fv(X + 0.5*h*k1, V + 0.5*h*l1, a, b);
[k3, l3] = fv(X + 0.5*h*k2, V + 0.5*h*l2, a, b);
[k4, l4] = fv(X + h*k3,     V + h*l3,     a, b);
X = X + (h/6)*(k1 + 2*k2 + 2*k3 + k4);
V = V + (h/6)*(l1 + 2*l2 + 2*l3 + l4);
end

function dX = f(X, a, b)
x = X(:,1); y = X(:,2); z = X(:,3);
dX = [-x + y + z, x.*y - z, -a.*x.*z + y + b];
end

function [dX, dV] = fv(X, V, a, b)
x = X(:,1); y = X(:,2); z = X(:,3);
dX = [-x + y + z, x.*y - z, -a.*x.*z + y + b];
dV = zeros(size(V));
for k = 0:2                       % her teget vektor icin dv = J v
    i = 3*k;
    v1 = V(:,i+1); v2 = V(:,i+2); v3 = V(:,i+3);
    dV(:,i+1) = -v1 + v2 + v3;
    dV(:,i+2) = y.*v1 + x.*v2 - v3;
    dV(:,i+3) = -a.*z.*v1 + v2 - a.*x.*v3;
end
end
