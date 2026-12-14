# Tugas Akhir Fisika Terapan (P16) — Teknik Instrumentasi ITS

Repository ini berisi kode simulasi numerik Python, skrip grafik Gnuplot, keluaran data, dan laporan lengkap untuk dua studi kasus Fisika Terapan.

## Anggota Kelompok
- **Naura Ratu Kanza Almahira** (NRP: `2042261024`)
- **Marsyauli Getsemani Siregar** (NRP: `2042261059`)
- **Shalsabila Aisyah Agustini** (NRP: `2042261070`)

## Struktur Repository
- `Laporan_Dinamika_Rotasi.pdf` — Laporan studi kasus transisi *roll-to-slip* pada silinder bermotor.
- `Laporan_Mekanika_Fluida_Venturi.pdf` — Laporan studi kasus aliran pipa bertekanan melalui Venturi meter, rugi gesek Colebrook–White, dan batas kavitasi.
- `proyek_rotasi_roll_to_slip/` — Simulasi Python modular (RK4), UI Tkinter, skrip Gnuplot, dan data/grafik keluaran.
- `proyek_fluida_venturi/` — Simulasi Python modular (`brentq` Colebrook–White & Venturi), UI Tkinter, skrip Gnuplot, dan data/grafik keluaran.

## Cara Menjalankan Simulasi
1. Pastikan Python 3, `numpy`, `scipy`, dan `gnuplot` sudah terpasang:
   ```bash
   pip install -r requirements.txt
