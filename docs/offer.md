# CSV Quality & Operations Report

Paket implementasi untuk operator e-commerce dan agensi yang menerima ekspor CSV berulang dan perlu memeriksa kualitas datanya sebelum digunakan dalam laporan operasional.

**Status:** demo teknis; belum ada pelanggan, testimoni, atau bukti kesediaan membayar. Harga berikut merupakan hipotesis untuk diuji, bukan transaksi yang sudah tersedia untuk checkout.

## Penawaran pilot

**US$250 untuk satu implementasi dengan ruang lingkup tetap:**

- Satu format CSV, satu konfigurasi aturan yang disepakati, dan satu alur pemrosesan lokal.
- Pemeriksaan kolom wajib, nilai kosong, duplikasi berdasarkan kunci yang disepakati, format angka, dan tanggal sesuai kemampuan versi yang diuji.
- Ekspor baris lolos, baris yang perlu diperiksa beserta alasannya, laporan JSON, dan laporan HTML.
- Dokumentasi menjalankan alat dan satu putaran perbaikan ketidaksesuaian terhadap kriteria penerimaan yang disepakati.
- Serah terima setelah calon pelanggan menyetujui contoh hasil dan ruang lingkup tertulis. Jadwal ditetapkan setelah ukuran serta variasi data ditinjau secara aman.

Tidak termasuk integrasi langsung marketplace, akses akun toko, pemulihan data hilang, penebakan nilai, pembukuan, audit keuangan, hosting produksi, atau dukungan tanpa batas. Format input tambahan, aturan baru, deployment, dan pemeliharaan mendapat penawaran terpisah. Tidak ada biaya bulanan yang otomatis dimulai.

Demo berlisensi MIT dapat dipakai sesuai lisensinya tanpa membeli jasa. Biaya pilot membeli penyesuaian, pengujian, dokumentasi, dan dukungan yang disepakati; bukan hak eksklusif atas demo publik. Lisensi kode khusus dan dependensi dicantumkan dalam kesepakatan implementasi sebelum pekerjaan berbayar dimulai.

## Memulai permintaan

Buka issue bertipe permintaan pilot di repositori dengan informasi berikut:

1. Masalah operasional dan hasil yang dibutuhkan.
2. Nama kolom, contoh data sintetis, perkiraan jumlah baris, dan frekuensi pemrosesan.
3. Aturan duplikasi, kolom wajib, format angka/tanggal, dan target penerimaan.
4. Kebutuhan menjalankan secara lokal atau dalam sistem internal yang sudah dimiliki.

**Jangan unggah data pelanggan, pesanan nyata, kredensial, atau berkas rahasia ke issue publik.** Tidak perlu mengirim data asli untuk penilaian awal. Saluran transfer privat, kewenangan penggunaan data, retensi, dan tanggung jawab para pihak harus disepakati sebelum menerima data nyata. Permintaan issue belum menjadi kontrak atau komitmen pengerjaan.

Untuk pembeli langsung, lihat [alur invoice dan pembayaran](payment-flow.md). Invoice jasa hanya dibuat setelah pembeli menyetujui lingkup dan jumlah akhir, serta akun penerima sah siap digunakan. Pembeli yang ditemukan melalui marketplace tetap memakai kontrak, komunikasi dan pembayaran platform asal. Tidak ada checkout aktif atau tagihan yang dikirim hanya karena seseorang mengisi formulir.

## Anggaran pengembangan pemilik

Anggaran maksimum yang diberikan pemilik proyek: **Rp2.000.000**. Pengeluaran tercatat untuk persiapan demo dan dokumen ini: **Rp0**. Ini batas anggaran, bukan izin menghabiskan seluruhnya dan bukan biaya yang sudah terjadi.

| Pos | Batas alokasi |
|---|---:|
| API AI jika diperlukan | Rp400.000 |
| Hosting/domain jika diperlukan | Rp300.000 |
| Pengujian/operasional | Rp300.000 |
| Cadangan | Rp1.000.000 |
| Total | Rp2.000.000 |

Demo inti berjalan lokal tanpa API AI. Langganan yang sudah dimiliki pengguna tidak dihitung sebagai pembelian baru. Biaya platform, payment gateway, pajak, dan infrastruktur pihak ketiga mengikuti ketentuannya sendiri; tidak diasumsikan gratis atau sudah termasuk dalam harga pilot. Tidak ada pembayaran yang diterima atau pembelian yang dilakukan melalui demo ini.

## English offer

**CSV Quality & Operations Report — US$250 pilot price hypothesis.** A fixed-scope local implementation for one CSV schema: agreed validation rules, accepted/review exports, JSON and HTML reports, setup documentation, and one correction round against agreed acceptance criteria. The MIT demo is free to use; the fee covers agreed implementation work. Additional formats, integrations, hosting, and ongoing support require a separate quote. No subscription starts automatically.

Open a pilot request using synthetic examples only. Do not post customer records, credentials, or confidential files in public issues. Private transfer terms, data authorization, delivery timing, and acceptance must be agreed before real data or paid work is accepted. This is data-quality tooling, not a financial audit. No income, sales, or time-saving outcome is guaranteed.
