# plot_graphs.gp — Jalankan dengan perintah: gnuplot plot_graphs.gp
set terminal pngcairo size 1000,600 enhanced font 'Arial,12'
set grid
set key left top

set output 'outputs/grafik1_transisi_roll_to_slip.png'
set title 'Transisi Menggelinding ke Slip (Torsi Ramp 6t, Permukaan Kering)'
set xlabel 'Waktu t (s)'
set ylabel 'Kecepatan (m/s)'
plot 'outputs/exp2_surf_kering.dat' using 1:2 with lines lw 2.5 lc rgb '#1D4ED8' title 'Kecepatan Linier v(t) [m/s]', \
     'outputs/exp2_surf_kering.dat' using 1:3 with lines lw 2.5 dt 2 lc rgb '#DC2626' title 'Kecepatan Keliling omega*R [m/s]'

set output 'outputs/grafik2_variasi_torsi_slip.png'
set title 'Pengaruh Torsi Motor terhadap Kecepatan Slip (Permukaan Kering)'
set xlabel 'Waktu t (s)'
set ylabel 'Kecepatan Slip v_{slip} (m/s)'
plot 'outputs/exp1_tau_12.dat' using 1:4 with lines lw 2.5 lc rgb '#0F766E' title 'tau = 12 N.m (Tanpa Slip)', \
     'outputs/exp1_tau_20.dat' using 1:4 with lines lw 2.5 lc rgb '#D97706' title 'tau = 20 N.m (Slip)', \
     'outputs/exp1_tau_30.dat' using 1:4 with lines lw 2.5 lc rgb '#DC2626' title 'tau = 30 N.m (Slip Kuat)'

set output 'outputs/grafik3_energi_hilang_permukaan.png'
set title 'Energi Hilang Akibat Slip pada 3 Kondisi Permukaan (Torsi Ramp 6t)'
set xlabel 'Waktu t (s)'
set ylabel 'Energi Hilang E_{loss} (J)'
plot 'outputs/exp2_surf_kering.dat' using 1:7 with lines lw 2.5 lc rgb '#1D4ED8' title 'Kering (mu_s=0.60, mu_k=0.45)', \
     'outputs/exp2_surf_lembap.dat' using 1:7 with lines lw 2.5 lc rgb '#D97706' title 'Lembap (mu_s=0.35, mu_k=0.25)', \
     'outputs/exp2_surf_licin.dat'  using 1:7 with lines lw 2.5 lc rgb '#DC2626' title 'Licin (mu_s=0.15, mu_k=0.10)'
