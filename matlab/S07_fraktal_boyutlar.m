% S07_FRAKTAL_BOYUTLAR  Kaplan-Yorke ve korelasyon (Grassberger-Procaccia) boyutu
close all; ayarlar;

S = load(fullfile(sonucKlasoru, 'lyapunov_spektrumu.mat'));
noktalar = [a0 b0; a1 b1];
renkler  = {renkYazar, renkYeni};
etiket   = {'a=2.90, b=0.25 (yazar)', 'a=3.00, b=0.35 (yeni)'};
dt = 0.5; M = 10000; theiler = 10;
rmin = 0.004; rmax = 0.05;
D2 = zeros(2,1);

fig = figure('visible', 'off');
for k = 1:2
    a = noktalar(k,1); b = noktalar(k,2);
    [~, Y] = ode45(@(t,X) rg_sistem(t,X,a,b), 0:dt:(500 + M*dt), X0, odeAyar);
    Y = Y(end-M+1:end, :);
    tic; [D2(k), r, C, u] = korelasyon_boyutu(Y, rmin, rmax, theiler, 45); toc;
    p = polyfit(log10(r(u)), log10(C(u)), 1);
    fprintf('%s :  D_KY = %.4f   D_2 = %.4f\n', etiket{k}, S.DKY(k), D2(k));

    subplot(1,2,1); hold on;
    plot(log10(r), log10(C), 'o', 'color', renkler{k}, 'markersize', 3);
    plot(log10(r(u)), polyval(p, log10(r(u))), '-', 'color', renkler{k}, 'linewidth', 1.2);
    subplot(1,2,2); hold on;
    lr = log10(r); lc = log10(C);
    egim = diff(lc) ./ diff(lr);
    plot((lr(1:end-1) + lr(2:end))/2, egim, '.-', 'color', renkler{k});
end
subplot(1,2,1); box on; grid on;
xlabel('log_{10} r'); ylabel('log_{10} C(r)'); title('(a) Korelasyon toplamı');
legend({etiket{1}, sprintf('eğim = %.3f', D2(1)), etiket{2}, sprintf('eğim = %.3f', D2(2))}, ...
       'location', 'northwest', 'fontsize', 7);
subplot(1,2,2); box on; grid on;
plot(log10([rmin rmin]), [0 3], 'k:'); plot(log10([rmax rmax]), [0 3], 'k:');
ylim([0.5 2.8]); xlabel('log_{10} r'); ylabel('d log C / d log r');
title('(b) Yerel eğim');
sekil_kaydet(fig, fullfile(sekilKlasoru, 'korelasyon_boyutu.png'), 16, 7.5);
DKY = S.DKY;
save(fullfile(sonucKlasoru, 'boyutlar.mat'), 'DKY', 'D2');
