function dX = rg_sistem(~, X, a, b)
% RG_SISTEM  Ray-Ghosh (2020) uc boyutlu kaotik sistemi
%
%   dx/dt = -x + y + z
%   dy/dt =  x*y - z
%   dz/dt = -a*x*z + y + b
%
% ode45 ile kullanim:
%   [t, X] = ode45(@(t,X) rg_sistem(t,X,a,b), tspan, X0, opts);

x = X(1); y = X(2); z = X(3);
dX = [ -x + y + z ;
        x*y - z ;
       -a*x*z + y + b ];
end
