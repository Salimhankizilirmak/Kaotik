% UYGULAMA_CALISTIR  Ray-Ghosh kaotik sistemi ile goruntu sifreleme uygulamasi
%
% Bu betik:
%   1) Goruntuyu yeni calisma noktasi (a = 3.00, b = 0.35) ile sifreler ve cozer,
%   2) Standart guvenlik olcutlerini hesaplar (histogram, entropi, korelasyon,
%      NPCR/UACI, anahtar hassasiyeti),
%   3) Yazarin noktasi (a = 2.90, b = 0.25) ile ayni olcutleri karsilastirir,
%   4) Iki yakin anahtarin ayrisma suresini iki calisma noktasi icin olcer,
%   5) Sekilleri ../rapor/sekiller klasorune, sayisal sonuclari cikti/
%      klasorune ve ../rapor/uyg_makro.tex dosyasina yazar.
%
% Kullanim (MATLAB ya da GNU Octave, bu klasorde):
%   >> uygulama_calistir
% Baska bir goruntu icin once:
%   >> goruntuDosyasi = 'resmim.png'; uygulama_calistir

if ~exist('goruntuDosyasi', 'var'), goruntuDosyasi = 'kameraman.png'; end
if ~exist('sekilGoster', 'var'),    sekilGoster = true; end
gor = 'on'; if ~sekilGoster, gor = 'off'; end

sekilKlasoru = fullfile('..', 'rapor', 'sekiller');
ciktiKlasoru = 'cikti';
if ~exist(sekilKlasoru, 'dir'), mkdir(sekilKlasoru); end
if ~exist(ciktiKlasoru, 'dir'), mkdir(ciktiKlasoru); end
set(0, 'defaultaxesfontsize', 9);
set(0, 'defaulttextfontsize', 9);
set(0, 'defaultaxestitlefontweight', 'normal');
renkYazar = [0.00 0.45 0.74];
renkYeni  = [0.85 0.20 0.10];

P = imread(goruntuDosyasi);
if ~isa(P, 'uint8'), P = im2uint8(P); end
fprintf('Goruntu: %s  (%s)\n', goruntuDosyasi, mat2str(size(P)));

% ------------------------------------------------------------------ 1) Sifrele / coz
anahtar = varsayilan_anahtar();
tic; C = rg_goruntu_sifrele(P, anahtar); tSif = toc;
tic; Q = rg_goruntu_coz(C, anahtar);     tCoz = toc;
dogru = isequal(P, Q);
fprintf('Sifreleme %.2f s, cozme %.2f s, kayipsiz cozme: %d\n', tSif, tCoz, dogru);
imwrite(C, fullfile(ciktiKlasoru, 'sifreli.png'));
imwrite(Q, fullfile(ciktiKlasoru, 'cozulmus.png'));

% ------------------------------------------------------------------ 2) Guvenlik olcutleri
o = guvenlik_olcutleri(P, C);

% Duz metin hassasiyeti: ortadaki tek pikseli 1 artir
P2 = P; m = round(size(P,1)/2); n = round(size(P,2)/2);
P2(m, n, 1) = uint8(mod(double(P2(m, n, 1)) + 1, 256));
C2 = rg_goruntu_sifrele(P2, anahtar);
[npcr, uaci] = npcr_uaci(C, C2);

% Anahtar hassasiyeti: x0'i 1e-14 degistir
anahtar2 = anahtar; anahtar2.x0 = anahtar.x0 + 1e-14;
C3 = rg_goruntu_sifrele(P, anahtar2);
[npcrK, uaciK] = npcr_uaci(C, C3);
Qyanlis = rg_goruntu_coz(C, anahtar2);
[npcrY, ~] = npcr_uaci(P, Qyanlis);
imwrite(Qyanlis, fullfile(ciktiKlasoru, 'yanlis_anahtarla_cozulmus.png'));

% ------------------------------------------------------------------ 3) Yazarin noktasi
anahtarY = anahtar; anahtarY.a = 2.90; anahtarY.b = 0.25;
CY  = rg_goruntu_sifrele(P, anahtarY);
oY  = guvenlik_olcutleri(P, CY);
CY2 = rg_goruntu_sifrele(P2, anahtarY);
[npcrYz, uaciYz] = npcr_uaci(CY, CY2);

% ------------------------------------------------------------------ 4) Anahtar ayrisma suresi
% Anahtar kutusundan 10 baslangic kosulu, her biri 1e-10 kaydirilmis ikiziyle
[gx, gy] = meshgrid(linspace(0.26, 0.34, 5), [0.17 0.23]);
B = [gx(:) gy(:) 0.10*ones(numel(gx),1)];
nB = size(B, 1); d0 = 1e-10; esik = 1e-2;
X  = [B; B + [d0 0 0].*ones(nB,1); B; B + [d0 0 0].*ones(nB,1)];
aV = [2.90*ones(2*nB,1); 3.00*ones(2*nB,1)];
bV = [0.25*ones(2*nB,1); 0.35*ones(2*nB,1)];
h = 0.01; T = 600; kay = 10; nK = round(T/h/kay);
mesafe = zeros(nK, 2*nB); tEks = (1:nK)*kay*h;
for k = 1:nK
    for j = 1:kay
        X = rg_rk4_adim(X, [], aV, bV, h);
    end
    D = sqrt(sum((X(nB+1:2*nB,:) - X(1:nB,:)).^2, 2));                 % yazar
    E = sqrt(sum((X(3*nB+1:4*nB,:) - X(2*nB+1:3*nB,:)).^2, 2));        % yeni
    mesafe(k, :) = [D.' E.'];
end
gecme = zeros(1, 2*nB);
for j = 1:2*nB
    i = find(mesafe(:, j) > esik, 1);
    if isempty(i), gecme(j) = NaN; else, gecme(j) = tEks(i); end
end
tAyrY = mean(gecme(1:nB));  tAyrN = mean(gecme(nB+1:end));
fprintf('Ayrisma suresi (1e-10 -> 1e-2): yazar %.0f, yeni %.0f zaman birimi\n', tAyrY, tAyrN);

% ------------------------------------------------------------------ 5) Sekiller
fig = figure('visible', gor);
basliklar = {'(a) Orijinal', '(b) Şifreli', '(c) Doğru anahtarla çözüm', ...
             '(d) Yanlış anahtarla çözüm'};
resimler = {P, C, Q, Qyanlis};
for k = 1:4
    axes('position', [0.01 + (k-1)*0.25, 0.03, 0.23, 0.80]);
    image(repmat(double(resimler{k}(:,:,1))/255, [1 1 3]));
    axis image off; title(basliklar{k}, 'fontsize', 9);
end
sekil_kaydet(fig, fullfile(sekilKlasoru, 'uyg_goruntuler.png'), 17, 5);

fig = figure('visible', gor);
nP = accumarray(double(P(:)) + 1, 1, [256 1]);
nC = accumarray(double(C(:)) + 1, 1, [256 1]);
subplot(1, 2, 1); bar(0:255, nP, 1, 'facecolor', [0.35 0.35 0.35], 'edgecolor', 'none');
xlim([0 255]); box on; xlabel('Piksel değeri'); ylabel('Piksel sayısı');
title('(a) Orijinal görüntü');
subplot(1, 2, 2); bar(0:255, nC, 1, 'facecolor', renkYeni, 'edgecolor', 'none');
xlim([0 255]); ylim([0 1.6*max(nC)]); box on; xlabel('Piksel değeri'); ylabel('Piksel sayısı');
title('(b) Şifreli görüntü');
sekil_kaydet(fig, fullfile(sekilKlasoru, 'uyg_histogram.png'), 16, 6);

fig = figure('visible', gor);
Ip = double(P(:,:,1)); Ic = double(C(:,:,1));
u1 = reshape(Ip(:, 1:end-1), [], 1); u2 = reshape(Ip(:, 2:end), [], 1);
v1 = reshape(Ic(:, 1:end-1), [], 1); v2 = reshape(Ic(:, 2:end), [], 1);
sec = 1:16:numel(u1);
subplot(1, 2, 1); plot(u1(sec), u2(sec), '.', 'color', [0.35 0.35 0.35], 'markersize', 3);
axis([0 255 0 255]); axis square; box on;
xlabel('p(i, j)'); ylabel('p(i, j+1)'); title(sprintf('(a) Orijinal, r = %.4f', o.korP(1)));
subplot(1, 2, 2); plot(v1(sec), v2(sec), '.', 'color', renkYeni, 'markersize', 3);
axis([0 255 0 255]); axis square; box on;
xlabel('c(i, j)'); ylabel('c(i, j+1)'); title(sprintf('(b) Şifreli, r = %.4f', o.korC(1)));
sekil_kaydet(fig, fullfile(sekilKlasoru, 'uyg_korelasyon.png'), 16, 7.5);

fig = figure('visible', gor); hold on;
ortY = mean(log10(mesafe(:, 1:nB)), 2);
ortN = mean(log10(mesafe(:, nB+1:end)), 2);
plot(tEks, ortY, '-', 'color', renkYazar, 'linewidth', 1.2);
plot(tEks, ortN, '-', 'color', renkYeni, 'linewidth', 1.2);
plot([0 T], log10([esik esik]), 'k--');
plot([tAyrY tAyrY], [-11 1], ':', 'color', renkYazar, 'linewidth', 1.2);
plot([tAyrN tAyrN], [-11 1], ':', 'color', renkYeni, 'linewidth', 1.2);
plot([anahtar.gecis anahtar.gecis], [-11 1], 'k-', 'linewidth', 0.6);
text(anahtar.gecis - 5, -10.3, 'seçilen geçiş süresi', 'fontsize', 8, 'horizontalalignment', 'right');
ylim([-11 1]); xlim([0 T]); box on; grid on;
xlabel('t (zaman birimi)'); ylabel('log_{10} |\Delta X(t)|');
legend({sprintf('yazar (a=2.90, b=0.25): %.0f', tAyrY), sprintf('yeni (a=3.00, b=0.35): %.0f', tAyrN), ...
        'eşik 10^{-2}'}, 'location', 'southeast', 'fontsize', 8);
title('10^{-10} farklı iki anahtarın yörüngeleri arasındaki uzaklık (10 anahtar çiftinin ortalaması)', 'fontsize', 8);
sekil_kaydet(fig, fullfile(sekilKlasoru, 'uyg_ayrisma.png'), 16, 7);

% ------------------------------------------------------------------ 6) Sonuclari yaz
f = fopen(fullfile(ciktiKlasoru, 'sonuclar.txt'), 'w');
fprintf(f, 'Goruntu: %s  boyut %s\n', goruntuDosyasi, mat2str(size(P)));
fprintf(f, 'Kayipsiz cozme: %d   sifreleme %.2f s   cozme %.2f s\n', dogru, tSif, tCoz);
fprintf(f, 'Entropi: orijinal %.4f  sifreli %.4f (yazar noktasi %.4f)\n', o.entropiP, o.entropiC, oY.entropiC);
fprintf(f, 'Ki-kare: orijinal %.1f  sifreli %.1f (yazar noktasi %.1f)  esik 293.25\n', o.kiKareP, o.kiKareC, oY.kiKareC);
fprintf(f, 'Korelasyon orijinal [Y D K]: %s\n', mat2str(o.korP, 4));
fprintf(f, 'Korelasyon sifreli  [Y D K]: %s\n', mat2str(o.korC, 4));
fprintf(f, 'Korelasyon yazar    [Y D K]: %s\n', mat2str(oY.korC, 4));
fprintf(f, 'NPCR/UACI (tek piksel): %.4f / %.4f   (yazar noktasi %.4f / %.4f)\n', npcr, uaci, npcrYz, uaciYz);
fprintf(f, 'Anahtar hassasiyeti (x0 + 1e-14): sifreli farki NPCR %.4f UACI %.4f; yanlis cozme NPCR %.4f\n', npcrK, uaciK, npcrY);
fprintf(f, 'Ayrisma suresi 1e-10 -> 1e-2: yazar %.1f  yeni %.1f\n', tAyrY, tAyrN);
fclose(f);
type(fullfile(ciktiKlasoru, 'sonuclar.txt'));

f = fopen(fullfile('..', 'rapor', 'uyg_makro.tex'), 'w');
fprintf(f, '%% uygulama_calistir.m tarafindan otomatik uretilmistir.\n');
yaz = @(ad, deger) fprintf(f, '\\newcommand{\\%s}{%s}\n', ad, deger);
yaz('UygEntP', sprintf('%.4f', o.entropiP));   yaz('UygEntC', sprintf('%.4f', o.entropiC));
yaz('UygChiP', sprintf('%.0f', o.kiKareP));    yaz('UygChiC', sprintf('%.1f', o.kiKareC));
yaz('UygKorPy', sprintf('%.4f', o.korP(1)));   yaz('UygKorPd', sprintf('%.4f', o.korP(2)));  yaz('UygKorPk', sprintf('%.4f', o.korP(3)));
yaz('UygKorCy', sprintf('%.4f', o.korC(1)));   yaz('UygKorCd', sprintf('%.4f', o.korC(2)));  yaz('UygKorCk', sprintf('%.4f', o.korC(3)));
yaz('UygNPCR', sprintf('%.2f', npcr));         yaz('UygUACI', sprintf('%.2f', uaci));
yaz('UygAnhNPCR', sprintf('%.2f', npcrK));     yaz('UygAnhUACI', sprintf('%.2f', uaciK));
yaz('UygYanlisNPCR', sprintf('%.2f', npcrY));
yaz('UygSureSif', sprintf('%.1f', tSif));      yaz('UygSureCoz', sprintf('%.1f', tCoz));
yaz('UygAyrYazar', sprintf('%.0f', tAyrY));    yaz('UygAyrYeni', sprintf('%.0f', tAyrN));
yaz('UygYzEnt', sprintf('%.4f', oY.entropiC)); yaz('UygYzChi', sprintf('%.1f', oY.kiKareC));
yaz('UygYzKory', sprintf('%.4f', oY.korC(1))); yaz('UygYzKord', sprintf('%.4f', oY.korC(2))); yaz('UygYzKork', sprintf('%.4f', oY.korC(3)));
yaz('UygYzNPCR', sprintf('%.2f', npcrYz));     yaz('UygYzUACI', sprintf('%.2f', uaciYz));
fclose(f);
fprintf('Bitti.\n');
