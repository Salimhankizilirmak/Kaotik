% S05_LYAPUNOV_HARITASI  (a,b) duzleminde en buyuk Lyapunov ussu haritasi
close all; ayarlar;
if ~exist('yenidenHesapla', 'var'), yenidenHesapla = true; end

av = 2.50:0.01:3.30;
bv = 0.20:0.004:0.40;
[AA, BB] = meshgrid(av, bv);
dosya = fullfile(sonucKlasoru, 'lyapunov_haritasi.mat');
if ~yenidenHesapla && exist(dosya, 'file')
    load(dosya);
else
    fprintf('%d x %d = %d nokta taraniyor...\n', numel(bv), numel(av), numel(AA)); tic;
    L = lyapunov_spektrumu(AA(:), BB(:), X0, 600, 300, 0.01, 10);
    toc;
    L1 = reshape(L(:,1), size(AA));
    save(dosya, 'av', 'bv', 'L1');
end

fig = figure('visible', 'off');
lyap_haritasi_ciz(av, bv, L1, 0.1);
cb = colorbar; ylabel(cb, '\lambda_1');
bb = linspace(0.2, 0.4, 200);
plot(4*(bb+1).^3 ./ (27*bb.^2), bb, 'b--', 'linewidth', 1);
plot(a0, b0, 'o', 'markersize', 7, 'markerfacecolor', renkYazar, 'markeredgecolor', 'k');
plot(a1, b1, 'p', 'markersize', 11, 'markerfacecolor', [0.1 0.8 0.2], 'markeredgecolor', 'k');
xlabel('a'); ylabel('b'); box on; axis([av(1) av(end) bv(1) bv(end)]);
text(a0+0.02, b0-0.008, 'yazar', 'fontsize', 10);
text(3.07, 0.30, 'ıraksayan bölge', 'fontsize', 10, 'color', [0.3 0.3 0.3]);
text(a1+0.03, b1+0.012, 'yeni', 'fontsize', 10, 'color', [0 0.5 0]);
text(3.10, 0.24, 'a = 4(b+1)^3/(27b^2)', 'color', 'b', 'fontsize', 9);
sekil_kaydet(fig, fullfile(sekilKlasoru, 'lyapunov_haritasi.png'), 16, 11);

[lmax, i] = max(L1(:));
fprintf('Haritadaki en buyuk lambda1 = %.4f  (a = %.3f, b = %.3f)\n', lmax, AA(i), BB(i));
