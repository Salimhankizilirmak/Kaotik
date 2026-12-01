% S09_SECIM_DOGRULAMA  Calisma noktasi seciminin dogrulanmasi
%  1) Kriz sinirina yakin (a=3.02, b=0.36) noktasinda gecici kaos
%  2) b = 0.35 kesitinde uzun sureli sinirlilik + uzun Lyapunov hesabi
%  3) Yeni noktada farkli baslangic kosullari
%  4) E1 denge noktasinin kararsiz manifoldu (gizli cekere karsi oz-uyarimli)
close all; ayarlar;
fid = fopen(fullfile(sonucKlasoru, 'secim_dogrulama.txt'), 'w');
yaz = @(varargin) [fprintf(varargin{:}), fprintf(fid, varargin{:})];

% ---- 1) gecici kaos
IC = [0.3 0.2 0.1; 0.1 0.1 0.1; 0.2 0.3 -0.1; 0.0 0.0 0.0];
tk = sinirli_kalma_suresi(3.02, 0.36, IC, 2e4);
yaz('(1) a=3.02, b=0.36 kacis zamanlari: %s\n', mat2str(round(tk.'), 6));
L = lyapunov_spektrumu(3.02, 0.36, X0, 600, 300, 0.01, 10);
yaz('    kisa sureli (T=600) lambda1 = %.4f\n', L(1));

% ---- 2) b = 0.35 kesiti, uzun hesap
Ak = (2.965:0.005:3.010).';
tk = sinirli_kalma_suresi([Ak; Ak], 0.35, [repmat(X0, numel(Ak), 1); repmat([0.1 0.1 0.1], numel(Ak), 1)], 1e5);
tk = min(reshape(tk, [], 2), [], 2);
Lk = lyapunov_spektrumu(Ak, 0.35*ones(size(Ak)), X0, 2e4, 1000, 0.01, 10);
yaz('(2) b = 0.35 kesiti (T = 20000):\n');
for i = 1:numel(Ak)
    yaz('    a = %.3f  sinirli = %6.0f  L = [%7.4f %7.4f %7.4f]\n', Ak(i), tk(i), Lk(i,:));
end

% ---- 3) yeni noktada baslangic kosullari
IC = [0.3 0.2 0.1; 0.1 0.1 0.1; 0.2 0.3 -0.1; 0.0 0.0 0.0; 0.5 -0.3 0.0; -0.1 0.1 0.2];
tk = sinirli_kalma_suresi(a1, b1, IC, 1e5);
yaz('(3) a=3.00, b=0.35 farkli baslangic kosullari:\n');
for i = 1:size(IC,1)
    yaz('    X0 = %s  sinirli kalma suresi = %g\n', mat2str(IC(i,:)), tk(i));
end

% ---- 4) E1'in kararsiz manifoldu
[E, ~] = denge_noktalari(a1, b1, false);
[Vv, Dd] = eig(rg_jakobiyen(E(1,:), a1));
[~, iu] = max(real(diag(Dd))); u = real(Vv(:,iu)).';
for s = [1 -1]
    [t, X] = ode45(@(t,X) rg_sistem(t,X,a1,b1), [0 3000], E(1,:) + s*1e-4*u, ...
                   odeset(odeAyar, 'Events', @kacis_olayi));
    if t(end) < 3000
        yaz('(4) E1 + (%+d)1e-4 u : t = %.1f aninda iraksadi\n', s, t(end));
    else
        yaz('(4) E1 + (%+d)1e-4 u : t = 3000''e kadar sinirli, son nokta %s\n', s, mat2str(X(end,:), 4));
    end
end
fclose(fid);

