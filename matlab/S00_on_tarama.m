% S00_ON_TARAMA  Genis aralikta kaba Lyapunov taramasi
% Amac: kaotik bolgelerin (a,b) duzleminde nerede bulundugunu gormek ve
% ayrintili taramanin yapilacagi bolgeyi belirlemek.
close all; ayarlar;
% yenidenHesapla = false verilirse daha once kaydedilen sonuclar kullanilir
if ~exist('yenidenHesapla', 'var'), yenidenHesapla = true; end

bolgeler = {linspace(0.5, 8, 76), linspace(0.01, 1.5, 75), '(a)';
            linspace(4, 40, 73),  linspace(0.005, 0.30, 60), '(b)'};
fig = figure('visible', 'off');
for k = 1:2
    av = bolgeler{k,1}; bv = bolgeler{k,2};
    [AA, BB] = meshgrid(av, bv);
    dosya = fullfile(sonucKlasoru, sprintf('on_tarama_%d.mat', k));
    if ~yenidenHesapla && exist(dosya, 'file')
        load(dosya);
    else
        fprintf('%s bolgesi: %d nokta\n', bolgeler{k,3}, numel(AA)); tic;
        L = lyapunov_spektrumu(AA(:), BB(:), X0, 500, 300, 0.01, 10);
        toc;
        L1 = reshape(L(:,1), size(AA));
        save(dosya, 'av', 'bv', 'L1');
    end
    [m, i] = max(L1(:));
    fprintf('  en buyuk lambda1 = %.4f (a = %.3f, b = %.3f)\n', m, AA(i), BB(i));

    subplot(1,2,k);
    lyap_haritasi_ciz(av, bv, L1, 0.1);
    bb = linspace(bv(1), bv(end), 300);
    plot(4*(bb+1).^3 ./ (27*bb.^2), bb, 'b--');
    if k == 1
        plot(a0, b0, 'o', 'markerfacecolor', renkYazar, 'markeredgecolor', 'k');
    end
    axis([av(1) av(end) bv(1) bv(end)]); box on;
    xlabel('a'); ylabel('b');
    text(0.04, 0.95, bolgeler{k,3}, 'units', 'normalized', 'fontsize', 11);
end
cb = colorbar; ylabel(cb, '\lambda_1');
sekil_kaydet(fig, fullfile(sekilKlasoru, 'on_tarama.png'), 16, 9);
