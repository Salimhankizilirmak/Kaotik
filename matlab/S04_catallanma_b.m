% S04_CATALLANMA_B  a = 3.00 sabitken b parametresine gore tarama
close all; ayarlar;

Bv = linspace(0.20, 0.375, 351);
A  = a1*ones(size(Bv));
h  = 0.01; tic;
[M, ~] = yerel_maksimumlar(A, Bv, X0, 400, 600, h, 300);
L = lyapunov_spektrumu(A, Bv, X0, 1500, 300, h, 10);
toc;
save(fullfile(sonucKlasoru, 'catallanma_b_a300.mat'), 'Bv', 'M', 'L');

fig = figure('visible', 'off');
subplot(2,1,1);
BB = repmat(Bv(:), 1, size(M,2));
plot(BB(:), M(:), '.', 'color', renkYeni, 'markersize', 1); hold on;
plot([b1 b1], [-1 1], 'k--', 'linewidth', 0.6);
xlim([Bv(1) Bv(end)]); ylim([min(M(:))-0.05, max(M(:))+0.05]);
ylabel('x_{max}'); box on; title(sprintf('(a) Çatallanma diyagramı, a = %.2f', a1));
subplot(2,1,2);
plot(Bv, L(:,1), 'color', renkYeni, 'linewidth', 1); hold on;
plot(Bv, L(:,2), 'color', [0.4 0.4 0.4], 'linewidth', 0.8);
plot([Bv(1) Bv(end)], [0 0], 'k:');
plot([b1 b1], [-0.3 0.2], 'k--', 'linewidth', 0.6);
xlim([Bv(1) Bv(end)]); ylim([-0.15 0.12]); box on;
xlabel('b'); ylabel('\lambda_1 , \lambda_2');
legend({'\lambda_1', '\lambda_2'}, 'location', 'southwest');
title('(b) Lyapunov üstelleri');
sekil_kaydet(fig, fullfile(sekilKlasoru, 'catallanma_b_a300.png'), 16, 12);
[lmax, i] = max(L(:,1));
fprintf('max lambda1 = %.4f  (b = %.4f)\n', lmax, Bv(i));
