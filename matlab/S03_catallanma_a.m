% S03_CATALLANMA_A  a parametresine gore catallanma diyagrami ve Lyapunov usleri
% Iki kesit: b = 0.25 (yazarin kesiti) ve b = 0.35 (yeni calisma noktasinin kesiti)
close all; ayarlar;

kesitler = {b0, linspace(2.40, 3.06, 331), 'b025', renkYazar, a0;
            b1, linspace(2.50, 3.06, 281), 'b035', renkYeni,  a1};
h = 0.01;

for k = 1:2
    b = kesitler{k,1}; A = kesitler{k,2}; renk = kesitler{k,4};
    B = b*ones(size(A));
    fprintf('b = %.2f kesiti: %d parametre degeri\n', b, numel(A)); tic;
    [M, ~] = yerel_maksimumlar(A, B, X0, 400, 600, h, 300);
    L = lyapunov_spektrumu(A, B, X0, 1500, 300, h, 10);
    toc;
    save(fullfile(sonucKlasoru, ['catallanma_a_' kesitler{k,3} '.mat']), 'A', 'b', 'M', 'L');

    fig = figure('visible', 'off');
    subplot(2,1,1);
    AA = repmat(A(:), 1, size(M,2));
    plot(AA(:), M(:), '.', 'color', renk, 'markersize', 1); hold on;
    plot([kesitler{k,5} kesitler{k,5}], [-1 1], 'k--', 'linewidth', 0.6);
    xlim([A(1) A(end)]); ylim([min(M(:))-0.05, max(M(:))+0.05]);
    ylabel('x_{max}'); box on; title(sprintf('(a) Çatallanma diyagramı, b = %.2f', b));
    subplot(2,1,2);
    plot(A, L(:,1), 'color', renk, 'linewidth', 1); hold on;
    plot(A, L(:,2), 'color', [0.4 0.4 0.4], 'linewidth', 0.8);
    plot([A(1) A(end)], [0 0], 'k:');
    plot([kesitler{k,5} kesitler{k,5}], [-0.3 0.2], 'k--', 'linewidth', 0.6);
    xlim([A(1) A(end)]); ylim([-0.15 0.12]); box on;
    xlabel('a'); ylabel('\lambda_1 , \lambda_2');
    legend({'\lambda_1', '\lambda_2'}, 'location', 'southwest');
    title('(b) Lyapunov üstelleri');
    sekil_kaydet(fig, fullfile(sekilKlasoru, ['catallanma_a_' kesitler{k,3} '.png']), 16, 12);

    [lmax, i] = max(L(:,1));
    fprintf('  max lambda1 = %.4f  (a = %.4f)\n', lmax, A(i));
end
