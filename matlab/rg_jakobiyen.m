function J = rg_jakobiyen(X, a)
% RG_JAKOBIYEN  Sistemin X=(x,y,z) noktasindaki Jacobian matrisi
x = X(1); y = X(2); z = X(3);
J = [ -1     1     1   ;
       y     x    -1   ;
     -a*z    1   -a*x ];
end
