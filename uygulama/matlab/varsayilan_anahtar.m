function anahtar = varsayilan_anahtar()
% VARSAYILAN_ANAHTAR  Uygulamada kullanilan ornek anahtar
%
% Parametreler bu calismada bulunan yeni calisma noktasidir (a = 3.00,
% b = 0.35). Gizli anahtar baslangic kosuludur (x0, y0, z0). Anahtar
% asagidaki kutunun icinden secilmelidir; bu kutudaki 6x6x6 = 216 noktalik
% izgaranin tamami 3000 zaman birimi boyunca sinirli kalmistir:
%   x0 in [0.25, 0.35],  y0 in [0.15, 0.25],  z0 in [0.05, 0.15]
% Kutunun disindaki bazi baslangic kosullarindan yorunge sonsuza gider;
% bu durumda kaotik_anahtar_dizisi hata verir.

anahtar.a  = 3.00;
anahtar.b  = 0.35;
anahtar.x0 = 0.312345678901234;
anahtar.y0 = 0.198765432109876;
anahtar.z0 = 0.101234567890123;
anahtar.gecis = 300;     % zaman birimi (yakin anahtarlarin ayrismasi icin)
anahtar.h  = 0.01;
end
