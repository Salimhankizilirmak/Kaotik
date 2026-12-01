function [deger, dur, yon] = kacis_olayi(~, X)
% KACIS_OLAYI  ode45 olay fonksiyonu: |x| = 50 olunca integrasyonu durdurur
deger = 50 - abs(X(1)); dur = 1; yon = 0;
end
