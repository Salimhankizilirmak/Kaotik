% S01_FAZ_PORTRELERI  ode45 ile faz portreleri (x-y, x-z, y-z ve 3B)
close all; ayarlar;

tspan  = [0 1500];
tgecis = 300;
noktalar = {a0, b0, 'yazar', renkYazar; a1, b1, 'yeni', renkYeni};
yorunge = cell(2,1);

for k = 1:2
    a = noktalar{k,1}; b = noktalar{k,2}; renk = noktalar{k,4};
    fprintf('ode45: a = %.3f, b = %.3f\n', a, b);
    [t, X] = ode45(@(t,X) rg_sistem(t,X,a,b), tspan, X0, odeAyar);
    X = X(t > tgecis, :);  t = t(t > tgecis);
    yorunge{k} = X;

    fig = figure('visible', 'off');
    subplot(2,2,1); plot(X(:,1), X(:,2), 'color', renk, 'linewidth', 0.3);
    xlabel('x'); ylabel('y'); title('(a) x-y düzlemi'); box on; axis tight;
    subplot(2,2,2); plot(X(:,1), X(:,3), 'color', renk, 'linewidth', 0.3);
    xlabel('x'); ylabel('z'); title('(b) x-z düzlemi'); box on; axis tight;
    subplot(2,2,3); plot(X(:,2), X(:,3), 'color', renk, 'linewidth', 0.3);
    xlabel('y'); ylabel('z'); title('(c) y-z düzlemi'); box on; axis tight;
    subplot(2,2,4); plot3(X(:,1), X(:,2), X(:,3), 'color', renk, 'linewidth', 0.3);
    xlabel('x'); ylabel('y'); zlabel('z'); title('(d) 3B faz uzayı');
    grid on; box on; view(-35, 25); axis tight;
    set(gca, 'fontsize', 8, 'xtick', -0.4:0.4:0.8, 'ytick', -0.6:0.3:0.6, 'ztick', -0.4:0.4:0.4);
    sekil_kaydet(fig, fullfile(sekilKlasoru, ['faz_' noktalar{k,3} '.png']), 16, 13);

    % zaman serisi
    fig = figure('visible', 'off');
    secim = t < tgecis + 200;
    plot(t(secim), X(secim,1), 'color', renk); box on;
    xlabel('t'); ylabel('x(t)'); axis tight;
    sekil_kaydet(fig, fullfile(sekilKlasoru, ['zaman_' noktalar{k,3} '.png']), 16, 5);
end

% iki cekerin ayni eksenlerde karsilastirilmasi
fig = figure('visible', 'off');
subplot(1,2,1); hold on;
plot(yorunge{1}(:,1), yorunge{1}(:,2), 'color', renkYazar, 'linewidth', 0.3);
plot(yorunge{2}(:,1), yorunge{2}(:,2), 'color', renkYeni,  'linewidth', 0.3);
xlabel('x'); ylabel('y'); box on; axis tight; title('(a) x-y izdüşümü');
legend({'a=2.90, b=0.25 (yazar)', 'a=3.00, b=0.35 (yeni)'}, 'location', 'northoutside', 'fontsize', 8);
subplot(1,2,2); hold on;
plot3(yorunge{1}(:,1), yorunge{1}(:,2), yorunge{1}(:,3), 'color', renkYazar, 'linewidth', 0.3);
plot3(yorunge{2}(:,1), yorunge{2}(:,2), yorunge{2}(:,3), 'color', renkYeni,  'linewidth', 0.3);
xlabel('x'); ylabel('y'); zlabel('z'); grid on; box on; view(-35,25); title('(b) 3B');
axis tight; set(gca, 'fontsize', 8, 'xtick', -0.4:0.4:0.8, 'ytick', -0.6:0.3:0.6, 'ztick', -0.4:0.4:0.4);
sekil_kaydet(fig, fullfile(sekilKlasoru, 'faz_karsilastirma.png'), 16, 8.5);

for k = 1:2
    Y = yorunge{k};
    fprintf('%s: x [%.3f, %.3f]  y [%.3f, %.3f]  z [%.3f, %.3f]\n', noktalar{k,3}, ...
        min(Y(:,1)), max(Y(:,1)), min(Y(:,2)), max(Y(:,2)), min(Y(:,3)), max(Y(:,3)));
end
