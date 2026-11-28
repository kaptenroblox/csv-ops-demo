# Kriteria penerimaan pilot

Dokumen ini merupakan templat kesepakatan, bukan bukti penerimaan pelanggan. Isi format CSV, aturan, volume, lingkungan, jadwal, dan contoh hasil sebelum pekerjaan berbayar dimulai.

## Ruang lingkup yang perlu disepakati

| Item | Isian bersama pelanggan |
|---|---|
| Sumber/jenis ekspor dan hak penggunaan | Belum disepakati |
| Encoding, delimiter, header, dan format kolom | Belum disepakati |
| Kunci duplikasi dan penanganan benturan | Belum disepakati |
| Kolom wajib, angka, tanggal, dan aturan trim | Belum disepakati |
| Volume maksimum dan lingkungan eksekusi | Belum disepakati |
| Contoh input/output sintetis yang disetujui | Belum disepakati |
| Jadwal serah terima dan satu putaran koreksi | Belum disepakati |

## Pemeriksaan sebelum serah terima

1. **Kebenaran aturan:** contoh sintetis yang disepakati menghasilkan klasifikasi baris dan alasan penolakan yang diharapkan. Nilai yang hilang tidak ditebak; aturan di luar ruang lingkup tidak dianggap telah diperiksa.
2. **Rekonsiliasi baris:** jumlah baris data yang diproses sama dengan jumlah baris lolos ditambah baris yang memerlukan pemeriksaan, sesuai definisi pada laporan. Berkas yang strukturnya rusak ditolak dengan pesan yang jelas, bukan dianggap berhasil dibersihkan.
3. **Jejak pemeriksaan:** ekspor baris yang memerlukan pemeriksaan memuat nomor baris sumber dan alasannya. Ekspor baris lolos mempertahankan urutan relatif input serta kolom asal, dengan perubahan trim dan proteksi formula sesuai kebijakan; tidak menambahkan nomor baris sumber. Duplikasi dengan data yang bertentangan mengikuti kebijakan yang disepakati dan tidak memilih nilai bisnis secara diam-diam.
4. **Perlindungan input/output:** input asli tidak diubah; output baru tidak menimpa data tanpa tindakan eksplisit. Konten laporan HTML di-escape, dan kebijakan formula spreadsheet ditampilkan pada dokumentasi/laporan.
5. **Dapat dijalankan ulang:** perintah terdokumentasi bekerja pada lingkungan yang disepakati; hasil data dan jumlah klasifikasi sama untuk input serta konfigurasi yang sama. Perbedaan timestamp eksekusi bukan perbedaan hasil data.

Pelanggan meninjau hasil terhadap contoh yang disepakati dan memberi persetujuan tertulis. Satu putaran koreksi mencakup ketidaksesuaian terhadap kriteria tersebut; penambahan aturan, format baru, integrasi, dan perubahan kebutuhan menjadi ruang lingkup baru.

## Batas makna hasil

Baris yang lolos memenuhi aturan konfigurasi yang dijalankan. Status lolos tidak membuktikan transaksi asli, saldo benar, kepatuhan pajak, bebas penipuan, atau kebenaran bisnis seluruh dataset. Laporan operasional ini bukan audit keuangan. Tidak ada jaminan penghematan waktu tertentu, pendapatan, atau hasil penjualan.

## English summary

Agree on one input schema, rules, volume, environment, synthetic fixtures, timing, and one correction round. Accept only after fixture results, row accounting, source traceability, input preservation, safe exports, and repeatability pass. Customer sign-off is still required. Passing configured checks does not establish financial or business truth; new requirements need a separate scope.
