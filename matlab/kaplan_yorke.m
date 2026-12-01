function D = kaplan_yorke(L)
% KAPLAN_YORKE  Lyapunov boyutu  D_KY = j + (L1+...+Lj)/|L_{j+1}|
% j : kismi toplami negatif olmayan en buyuk indis
L = sort(L(:), 'descend');
cs = cumsum(L);
j = find(cs >= 0, 1, 'last');
if isempty(j),          D = 0;           return; end
if j == numel(L),       D = numel(L);    return; end
D = j + cs(j)/abs(L(j+1));
end
