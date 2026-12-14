# plot_graphs.gp — Jalankan dengan perintah: gnuplot plot_graphs.gp
set terminal pngcairo size 1000,600 enhanced font 'Arial,12'
set grid
set key left top

set output 'outputs/grafik1_venturi_dp_vs_q.png'
set title 'Kurva Beda Tekanan Venturi terhadap Debit untuk 3 Rasio Beta'
set xlabel 'Debit Aliran Q (L/min)'
set ylabel 'Beda Tekanan Delta P (kPa)'
plot 'outputs/exp1_beta_40.dat' using 1:2 with lines lw 2.5 lc rgb '#DC2626' title 'beta = 0.40 (d = 40 mm)', \
     'outputs/exp1_beta_55.dat' using 1:2 with lines lw 2.5 lc rgb '#1D4ED8' title 'beta = 0.55 (d = 55 mm)', \
     'outputs/exp1_beta_70.dat' using 1:2 with lines lw 2.5 lc rgb '#0F766E' title 'beta = 0.70 (d = 70 mm)'

set output 'outputs/grafik2_batas_kavitasi.png'
set title 'Evaluasi Margin Kavitasi: Tekanan Leher P2 terhadap Debit'
set xlabel 'Debit Aliran Q (L/min)'
set ylabel 'Tekanan Statis Leher P2 (kPa abs)'
set yrange [-50:220]
set key left bottom
plot 'outputs/exp1_beta_40.dat' using 1:3 with lines lw 2.5 lc rgb '#DC2626' title 'beta = 0.40', \
     'outputs/exp1_beta_55.dat' using 1:3 with lines lw 2.5 lc rgb '#1D4ED8' title 'beta = 0.55', \
     'outputs/exp1_beta_70.dat' using 1:3 with lines lw 2.5 lc rgb '#0F766E' title 'beta = 0.70', \
     2.339 with lines lw 2 dt 2 lc rgb '#111827' title 'Batas Kavitasi P_{vap} = 2.34 kPa'

set output 'outputs/grafik3_rugi_head_kekasaran.png'
set title 'Rugi Head Gesekan Pipa Sepanjang 100 m (Variasi Kekasaran Material)'
set xlabel 'Debit Aliran Q (L/min)'
set ylabel 'Rugi Head Gesekan h_f (m)'
set yrange [*:*]
set key left top
plot 'outputs/exp2_pipe_pvc.dat'         using 1:4 with lines lw 2.5 lc rgb '#0F766E' title 'PVC Halus (eps = 0.0015 mm)', \
     'outputs/exp2_pipe_baja_baru.dat'   using 1:4 with lines lw 2.5 lc rgb '#1D4ED8' title 'Baja Baru (eps = 0.045 mm)', \
     'outputs/exp2_pipe_baja_korosi.dat' using 1:4 with lines lw 2.5 lc rgb '#DC2626' title 'Baja Korosi (eps = 0.50 mm)'
