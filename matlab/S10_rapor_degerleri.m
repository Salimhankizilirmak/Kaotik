% S10_RAPOR_DEGERLERI  Rapordaki sayisal degerleri sonuc dosyalarindan
% okuyup LaTeX makrolari olarak ../rapor/sonuclar_makro.tex dosyasina yazar.
close all; ayarlar;

S  = load(fullfile(sonucKlasoru, 'lyapunov_spektrumu.mat'));
B  = load(fullfile(sonucKlasoru, 'boyutlar.mat'));
Dv = load(fullfile(sonucKlasoru, 'diverjans.mat'));
C1 = load(fullfile(sonucKlasoru, 'catallanma_a_b025.mat'));
C2 = load(fullfile(sonucKlasoru, 'catallanma_a_b035.mat'));
C3 = load(fullfile(sonucKlasoru, 'catallanma_b_a300.mat'));
H  = load(fullfile(sonucKlasoru, 'hassasiyet.mat'));

LA = S.Ltum(1,:); LB = S.Ltum(2,:);
f4 = @(v) sprintf('%.4f', v);

m = {};
m(end+1,:) = {'LyaA', f4(LA(1))}; m(end+1,:) = {'LybA', f4(LA(2))}; m(end+1,:) = {'LycA', f4(LA(3))};
m(end+1,:) = {'LyaB', f4(LB(1))}; m(end+1,:) = {'LybB', f4(LB(2))}; m(end+1,:) = {'LycB', f4(LB(3))};
m(end+1,:) = {'SumA', f4(sum(LA))}; m(end+1,:) = {'SumB', f4(sum(LB))};
m(end+1,:) = {'DivA', f4(Dv.diverjans(1))}; m(end+1,:) = {'DivB', f4(Dv.diverjans(2))};
m(end+1,:) = {'DkyA', f4(B.DKY(1))}; m(end+1,:) = {'DkyB', f4(B.DKY(2))};
m(end+1,:) = {'DtwoA', sprintf('%.3f', B.D2(1))}; m(end+1,:) = {'DtwoB', sprintf('%.3f', B.D2(2))};
m(end+1,:) = {'DkyFark', f4(B.DKY(2) - B.DKY(1))};
m(end+1,:) = {'DtwoFark', sprintf('%.3f', B.D2(2) - B.D2(1))};
m(end+1,:) = {'ArtisYuzde', sprintf('%.0f', 100*(LB(1)/LA(1) - 1))};
m(end+1,:) = {'TlyapA', sprintf('%.1f', 1/LA(1))}; m(end+1,:) = {'TlyapB', sprintf('%.1f', 1/LB(1))};
m(end+1,:) = {'TlyapAzalma', sprintf('%.0f', 100*(1 - LA(1)/LB(1)))};

% kesitler: kriz (son sinirli deger) ve en buyuk lambda1
sonA = C1.A(find(isfinite(C1.L(:,1)), 1, 'last'));
[mx, i] = max(C1.L(:,1));
m(end+1,:) = {'KrizA', sprintf('%.3f', sonA)};
m(end+1,:) = {'MaxLkesitA', f4(mx)}; m(end+1,:) = {'MaxAkesitA', sprintf('%.3f', C1.A(i))};
[mx, i] = max(C2.L(:,1));
m(end+1,:) = {'MaxLkesitB', f4(mx)}; m(end+1,:) = {'MaxAkesitB', sprintf('%.3f', C2.A(i))};
m(end+1,:) = {'KrizAb', sprintf('%.3f', C2.A(find(isfinite(C2.L(:,1)), 1, 'last')))};
sonB = C3.Bv(find(isfinite(C3.L(:,1)), 1, 'last'));
[mx, i] = max(C3.L(:,1));
m(end+1,:) = {'KrizB', sprintf('%.3f', sonB)};
m(end+1,:) = {'MaxLkesitBb', f4(mx)}; m(end+1,:) = {'MaxBkesitBb', sprintf('%.3f', C3.Bv(i))};
m(end+1,:) = {'AyrismaZamani', sprintf('%.0f', H.tAyr)};


% ---- S09 ciktisindan secim tablosu ve gecici kaos degerleri
metin = fileread(fullfile(sonucKlasoru, 'secim_dogrulama.txt'));
satirlar = regexp(metin, '\n', 'split');
fid = fopen(fullfile('..', 'rapor', 'secim_tablosu.tex'), 'w');
fprintf(fid, '\\begin{tabular}{@{}cccccc@{}}\n\\toprule\n');
fprintf(fid, '$a$ & Sınırlı kalma süresi & $\\lambda_1$ & $\\lambda_2$ & $\\lambda_3$ & $D_{\\mathrm{KY}}$ \\\\\n\\midrule\n');
for k = 1:numel(satirlar)
    s = satirlar{k};
    v = sscanf(s, '    a = %f  sinirli = %f  L = [%f %f %f]');
    if numel(v) == 5
        if abs(v(1) - a1) < 1e-9, kalin = '\bfseries '; else, kalin = ''; end
        if v(2) >= 1e5, sure = '\geq 10^5'; else, sure = sprintf('%.0f', v(2)); end
        satir = sprintf('%s%.3f & $%s$ & %.4f & %.4f & %.4f & %.4f \\\\\n', kalin, v(1), ...
            sure, v(3), v(4), v(5), kaplan_yorke(v(3:5)));
        fprintf(fid, '%s', strrep(satir, '-0.0000', '0.0000'));
    end
    if strncmp(s, '(1)', 3)
        z = regexp(s, '\[(.*)\]', 'tokens'); z = str2num(z{1}{1});
        m(end+1,:) = {'GeciciZaman', sprintf('%d--%d', round(min(z)), round(max(z)))};
    end
    if ~isempty(strfind(s, 'kisa sureli'))
        esit = strfind(s, '=');
        m(end+1,:) = {'GeciciL', sprintf('%.3f', sscanf(s(esit(end)+1:end), '%f'))};
    end
end
fprintf(fid, '\\bottomrule\n\\end{tabular}\n');
fclose(fid);

fid = fopen(fullfile('..', 'rapor', 'sonuclar_makro.tex'), 'w');
fprintf(fid, '%% Bu dosya matlab/S10_rapor_degerleri.m tarafindan otomatik uretilmistir.\n');
for k = 1:size(m,1)
    fprintf(fid, '\\newcommand{\\%s}{%s}\n', m{k,1}, m{k,2});
    fprintf('%-14s = %s\n', m{k,1}, m{k,2});
end
fclose(fid);
fprintf('GeciciZaman = %s, GeciciL = %s\n', m{end-1,2}, m{end,2});
