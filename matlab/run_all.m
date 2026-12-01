% RUN_ALL  Tum analizleri sirasiyla calistirir.
% MATLAB'de matlab/ klasorunde iken:  >> run_all
% S00 ve S09 uzun surer (Octave'da her biri 20-40 dk); MATLAB'de cok daha hizlidir.
betikler = {'S00_on_tarama', 'S01_faz_portreleri', 'S02_denge_ve_ozdegerler', ...
            'S03_catallanma_a', 'S04_catallanma_b', 'S05_lyapunov_haritasi', ...
            'S06_lyapunov_yakinsama', 'S07_fraktal_boyutlar', 'S08_hassasiyet', ...
            'S09_secim_dogrulama', 'S10_rapor_degerleri'};
for i = 1:numel(betikler)
    fprintf('\n===== %s =====\n', betikler{i});
    run(betikler{i});
end
