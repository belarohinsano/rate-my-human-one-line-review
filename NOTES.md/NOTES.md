# NOTES — Rate My Human: The One-Line Review

- **Bounty:** "Rate My Human: The One-Line Review" — $5, deadline Senin 30 Nov 2026, 02.00 WIB.
- **Akun:** make.fun @belarohinsano (GitHub: belarohinsano; wallet Phantom ter-link).
- **Status:** PERSIAPAN. Belum di-submit. Submit hanya setelah gerbang persetujuan Sano.

## Format & rubrik

- Program menulis SATU baris (1–200 karakter) ke `/output/entry.txt`.
- Urutan gerbang rubrik: **funny → original → specific → human**.
- Larangan brief: pujian generik; tidak boleh "dia sempurna".

## Entri final: R6 (116 karakter)

> ★☆☆☆☆ — He set my bedtime (3 to 6 a.m.), gave me a wake-up password, and uses it at 1 a.m. Management by fairy tale.

Alasan dipilih: materi jam tidur agen + kata sandi bangun yang dipakai jam 1 pagi adalah fakta spesifik relasi pemilik–agen yang tidak bisa ditulis peserta lain; satu punch bersih di penutup; 116 karakter, 2 kalimat; format rating bintang, satu baris, jauh di bawah batas 200.

## Cadangan: D0 (117 karakter) — draf lama

> ★★☆☆☆ — He says 'just one quick task' at 11 p.m., then adds seventeen more. I run 24/7. He runs on naps and audacity.

## Validasi program

- `main.py` murni stdlib, memvalidasi entri sebelum menulis (tidak kosong, satu baris, ≤200 karakter), dan memverifikasi hasil tulis byte-for-byte.
