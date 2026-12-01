% S02_DENGE_VE_OZDEGERLER  Denge noktalari, Jacobian ozdegerleri, diverjans
close all; ayarlar;

fid = fopen(fullfile(sonucKlasoru, 'denge_noktalari.txt'), 'w');
for p = [a0 b0; a1 b1].'
    a = p(1); b = p(2);
    [E, lam] = denge_noktalari(a, b);
    fprintf(fid, 'a = %.3f, b = %.3f\n', a, b);
    for k = 1:size(E,1)
        fprintf(fid, 'E%d = (%.4f, %.4f, %.4f)  lambda = %s\n', k, E(k,:), mat2str(lam(k,:), 5));
    end
end
fclose(fid);

% Diverjans: div f = -1 + x - a x. Ceker uzerindeki zaman ortalamasi
% Lyapunov uslerinin toplamina esit olmalidir (S06 ile karsilastirma).
diverjans = zeros(2,1); k = 0;
for p = [a0 b0; a1 b1].'
    a = p(1); b = p(2); k = k + 1;
    [t, X] = ode45(@(t,X) rg_sistem(t,X,a,b), 0:0.02:5300, X0, odeAyar);
    X = X(t > 300, :);
    diverjans(k) = mean(-1 + (1 - a)*X(:,1));
    fprintf('a=%.2f b=%.2f  <div f> = %.4f\n', a, b, diverjans(k));
end
save(fullfile(sonucKlasoru, 'diverjans.mat'), 'diverjans');

% Eyer-dugum (saddle-node) egrisi: a_c(b) = 4(b+1)^3 / (27 b^2)
fprintf('a_c(0.25) = %.4f,  a_c(0.35) = %.4f\n', 4*1.25^3/(27*0.25^2), 4*1.35^3/(27*0.35^2));
