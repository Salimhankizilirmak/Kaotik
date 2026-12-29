function [npcr, uaci] = npcr_uaci(C1, C2)
% NPCR_UACI  Iki sifreli goruntu arasindaki farklilik olcutleri (yuzde)
%   NPCR : farkli olan piksellerin orani        (ideal ~ 99.61)
%   UACI : ortalama yogunluk farki / 255        (ideal ~ 33.46)
D = double(C1(:)) ~= double(C2(:));
npcr = 100 * mean(D);
uaci = 100 * mean(abs(double(C1(:)) - double(C2(:))) / 255);
end
