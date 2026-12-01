% S06_LYAPUNOV_YAKINSAMA  Iki calisma noktasi icin Lyapunov spektrumu
close all; ayarlar;

T = 5000; Tgecis = 500; h = 0.01;
fig = figure('visible', 'off');
noktalar = [a0 b0; a1 b1];
basliklar = {'(a) a = 2.90, b = 0.25 (yazar)', '(b) a = 3.00, b = 0.35 (yeni)'};
Ltum = zeros(2,3);
for k = 1:2
    a = noktalar(k,1); b = noktalar(k,2); tic;
    [L, Lg, tg] = lyapunov_spektrumu(a, b, X0, T, Tgecis, h, 10);
    toc;
    Ltum(k,:) = L;
    fprintf('a=%.2f b=%.2f  L = [%.4f %.4f %.4f]  toplam = %.4f  D_KY = %.4f\n', ...
        a, b, L, sum(L), kaplan_yorke(L));
    subplot(1,2,k);
    semilogx(tg, Lg(:,1), 'r', tg, Lg(:,2), 'k', tg, Lg(:,3), 'b', 'linewidth', 1);
    grid on; box on; xlabel('t'); ylabel('\lambda_i'); title(basliklar{k});
    xlim([tg(1) tg(end)]); ylim([-1.1 0.4]);
    legend({'\lambda_1', '\lambda_2', '\lambda_3'}, 'location', 'east');
end
sekil_kaydet(fig, fullfile(sekilKlasoru, 'lyapunov_yakinsama.png'), 16, 7);
DKY = [kaplan_yorke(Ltum(1,:)); kaplan_yorke(Ltum(2,:))];
save(fullfile(sonucKlasoru, 'lyapunov_spektrumu.mat'), 'Ltum', 'DKY', 'noktalar');
