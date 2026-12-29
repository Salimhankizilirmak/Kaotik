function sekil_kaydet(fig, dosya, genislik, yukseklik)
% SEKIL_KAYDET  Sekli rapor icin 300 dpi PNG olarak kaydeder (olcu: cm)
if nargin < 3, genislik = 16; end
if nargin < 4, yukseklik = 12; end
set(fig, 'PaperUnits', 'centimeters');
set(fig, 'PaperPosition', [0 0 genislik yukseklik]);
set(fig, 'PaperSize', [genislik yukseklik]);
print(fig, dosya, '-dpng', '-r300');
fprintf('  kaydedildi: %s\n', dosya);
end
