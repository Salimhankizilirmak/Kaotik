% S08_HASSASIYET  Baslangic kosullarina hassas bagimlilik (yeni nokta)
close all; ayarlar;

d0 = 1e-8;
[t, X1] = ode45(@(t,X) rg_sistem(t,X,a1,b1), 0:0.05:400, X0, odeAyar);
[~, X2] = ode45(@(t,X) rg_sistem(t,X,a1,b1), 0:0.05:400, X0 + [d0 0 0], odeAyar);
d = sqrt(sum((X1 - X2).^2, 2));

S = load(fullfile(sonucKlasoru, 'lyapunov_spektrumu.mat'));
fig = figure('visible', 'off');
subplot(2,1,1);
plot(t, X1(:,1), 'color', renkYeni); hold on; plot(t, X2(:,1), 'k--');
xlim([0 400]); ylim([-0.6 1.0]); box on; ylabel('x(t)');
legend({'x_0 = (0.3, 0.2, 0.1)', 'x_0 + (10^{-8}, 0, 0)'}, 'location', 'north', 'orientation', 'horizontal');
title('(a) Zaman serileri');
subplot(2,1,2);
% referans dogrusu: egim lambda1, kesisim dogrusal buyume bolgesine uydurulur
lam1 = S.Ltum(2,1);
sec = (t > 60) & (t < 190);
c = mean(log(d(sec)) - lam1*t(sec));
semilogy(t, d, 'k'); hold on;
semilogy(t, exp(c + lam1*t), 'r--', 'linewidth', 1);
xlim([0 400]); ylim([1e-10 10]); box on; xlabel('t'); ylabel('||\delta(t)||');
set(gca, 'ytick', 10.^(-10:2:0));
tAyr = t(find(d > 0.05, 1));
fprintf('yorungeler arasi uzaklik ilk kez 0.05''i t = %.1f aninda asti\n', tAyr);
legend({'iki yörünge arası uzaklık', sprintf('e^{\\lambda_1 t} eğimi (\\lambda_1 = %.4f)', lam1)}, 'location', 'southeast');
title('(b) Ayrışma');
sekil_kaydet(fig, fullfile(sekilKlasoru, 'hassasiyet.png'), 16, 10);
save(fullfile(sonucKlasoru, 'hassasiyet.mat'), 'tAyr');
