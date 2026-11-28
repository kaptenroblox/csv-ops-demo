# Validasi awal pasar: CSV Ops

Tanggal pemeriksaan sumber: **28 November 2026 (WIB)**.

**Keputusan: lanjutkan demo dan pengujian pilot; tunda pembangunan SaaS dan pengeluaran untuk iklan.** Masalah kualitas CSV terbukti ada. Kesediaan membayar penawaran ini belum terbukti: belum ada wawancara, calon pelanggan yang menyatakan minat, pesanan, deposit, atau transaksi. Tidak ada pihak yang dihubungi dalam riset ini.

## Bukti masalah dan batas kesimpulan

| Sumber primer | Temuan yang diamati | Implikasi untuk produk | Batas bukti |
| --- | --- | --- | --- |
| [Shopify: troubleshooting product CSV imports](https://help.shopify.com/en/manual/products/import-export/common-import-issues) | Dokumentasi aktif membahas UTF-8, kutip salah, header hilang, kolom kuantitas/harga, dan opsi produk yang tidak unik. | Preflight dengan kesalahan per baris dan schema yang dinyatakan jelas berguna sebelum pemindahan data. | Dokumentasi dukungan membuktikan kategori masalah; tidak mengukur jumlah pembeli atau anggaran. |
| [Shopify Community: missing Title header](https://community.shopify.com/t/invalid-csv-header-missing-headers-title/120651/1) | Posting asli Mei 2022 menyebut beberapa jam gagal impor. Penulis kemudian mengidentifikasi delimiter titik koma; pengguna lain November 2022 melaporkan masalah pada sekitar 5.000 produk. Ada laporan lanjutan Oktober 2023. | Jelaskan delimiter dan header dengan pesan yang mudah ditindaklanjuti. | Bukti pengalaman langsung yang lama, bukan permintaan jasa aktif tahun 2026. Baca posting pengguna, bukan hanya ringkasan AI di halaman. |
| [WooCommerce: Product CSV Import Schema](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | Wiki diperbarui 4 Mei 2026; ada aturan UTF-8, zona waktu, boolean 1/0, SKU, ID, dan kutip untuk nilai majemuk. | Aturan bergantung tujuan. Simpan schema dan asumsi sebagai konfigurasi; pertahankan identifier sebagai teks. | Schema produk WooCommerce tidak sama dengan schema pesanan generik demo ini. |
| [WooCommerce issue #53676](https://github.com/woocommerce/woocommerce/issues/53676) | Laporan pengguna Desember 2024 mengenai path impor memiliki tanggapan maintainer Juli 2026 yang menunjuk pekerjaan terkait. | Sebagian kegagalan ada di integrasi/platform. Kontrak jasa harus membatasi apa yang diselesaikan cleaner lokal. | Ini bug path, bukan bukti bahwa cleaner akan memperbaikinya; tidak ada hadiah atau tawaran pembelian yang terverifikasi. |

Riset ini memvalidasi **keberadaan masalah**, bukan product-market fit. Tidak ditemukan bukti langsung bahwa agensi Indonesia tertentu akan membayar harga yang diusulkan. Jangan memakai jumlah posting, harga pesaing, atau label GitHub sebagai proyeksi pendapatan.

## Pesaing dan alternatif yang sudah tersedia

| Alternatif resmi | Harga/posisi yang terlihat | Implikasi |
| --- | --- | --- |
| [OpenRefine](https://openrefine.org/) | Gratis dan open source; pembersihan dan transformasi lokal, termasuk clustering dan riwayat operasi. | Privasi lokal dan fitur trim/duplikat saja tidak cukup sebagai pembeda. |
| [CSVbox](https://csvbox.io/pricing/) | Halaman yang diperiksa menampilkan Startup US$16/bulan **ditagih tahunan**, Pro US$39/bulan ditagih tahunan; sandbox gratis memiliki batas baris rendah. Ada mapping, validasi, laporan kesalahan, dan integrasi. | Cleaner umum bersaing dengan alat murah yang matang. Angka ekuivalen bulanan tidak berarti pembayaran bulanan US$16 tersedia. |
| [Dromo](https://dromo.io/pricing) | Professional US$599/bulan, mencakup 250 impor; berikutnya US$3/impor menurut halaman harga. Sandbox pengembangan tersedia. | Kategori importer memiliki harga komersial, tetapi cakupan Dromo jauh lebih luas daripada demo. Harga vendor tidak membuktikan penawaran kita laku. |

Harga merupakan snapshot halaman resmi, bukan penawaran mengikat. Tidak ada langganan pesaing yang dibeli. Klaim sertifikasi dan ukuran pelanggan vendor tidak diaudit dalam riset ini.

## Niche dan penawaran yang direkomendasikan

**Niche awal:** agensi kecil atau tim operasi e-commerce yang menerima ekspor pesanan berulang dan memerlukan pemeriksaan konsisten sebelum laporan mingguan. Pembeli sasaran adalah penanggung jawab operasi/agensi; pengguna harian adalah analis/admin. Rekomendasi segmen ini adalah hipotesis yang perlu diuji.

**Yang dijual:** konfigurasi workflow untuk satu format CSV yang disepakati, aturan kualitas terdokumentasi, laporan pengecualian HTML, dan serah-terima cara menjalankan ulang. Demo generik adalah bukti pengerjaan. Jangan mengiklankannya sebagai importer Shopify/WooCommerce tersertifikasi, rekonsiliasi akuntansi, atau alat yang menjamin laporan keuangan benar.

Pembeda yang perlu dibuktikan melalui pilot: aturan khusus pelanggan, perubahan yang dapat ditelusuri, input asli tetap utuh, laporan masalah yang dapat ditindaklanjuti, dan penghematan waktu kerja berulang. Aturan tidak boleh menebak harga, mengisi identifier hilang, atau menghapus baris hanya karena order_id berulang: satu pesanan bisa memiliki beberapa line item.

## Hipotesis harga dan uji pembelian

- Pilot terbatas: **US$250** untuk satu schema, satu contoh sintetis yang disetujui, satu workflow lokal dan satu putaran koreksi terhadap kriteria penerimaan. Harga uji untuk agensi, termasuk calon pembeli internasional; belum ada pembeli atau bukti bahwa harga ini diterima. Lihat penawaran resmi proyek di [offer.md](offer.md).
- Implementasi lebih lengkap dan pemeliharaan: penawaran terpisah setelah cakupan, format, dan kriteria penerimaan disepakati. Tidak ada biaya bulanan otomatis atau harga pemeliharaan tervalidasi.

Jangan menghitung target ribuan dolar dari harga ini sebelum mengetahui tingkat konversi, biaya dukungan, dan retensi. Jangan membeli domain, API berbayar, atau iklan sebelum ada alasan operasional. Anggaran maksimum pengguna Rp2.000.000 adalah batas belanja, bukan target belanja.

## Lima kriteria penerimaan pilot

1. **Schema eksplisit:** kolom, delimiter, tanggal, desimal, mata uang, dan arti satu baris disepakati; field di luar schema dipertahankan atau ditolak dengan pesan jelas.
2. **Tidak kehilangan data diam-diam:** jumlah baris masuk dan setiap kategori hasil dapat direkonsiliasi; duplikat dan nilai ambigu ditandai/ditinjau; input asli tidak ditimpa.
3. **Aturan dan laporan dapat diuji:** contoh salah yang disepakati terdeteksi, data benar tidak dibuang, nomor baris/penyebab tersedia, dan perhitungan contoh cocok dengan hitungan manual.
4. **Keamanan dan privasi dapat didemonstrasikan:** tidak ada upload otomatis ke layanan AI; hanya data sintetis di repo/demo; data dan laporan pelanggan tidak dipublikasikan; spreadsheet formula dan HTML diperlakukan secara aman.
5. **Hasil operasional dapat diulang:** operator menjalankan ulang workflow pada format yang sama dan mendapat hasil konsisten; pilot mencatat waktu proses lama vs baru tanpa mengklaim penghematan sebelum diukur.

## Keputusan go/no-go berikutnya

**GO sekarang:** demo lokal, pengujian, dokumentasi berbahasa jelas, dan penawaran pilot berlingkup tetap.

**GO menuju jasa berbayar:** minimal 3 calon pembeli yang relevan mengonfirmasi masalah berulang, 2 bersedia memberikan contoh anonim yang sah, dan 1 menyetujui pilot berbayar dengan kriteria penerimaan. Ini ambang keputusan yang diusulkan, bukan hasil yang sudah tercapai. Pengiriman pesan atau penawaran kepada pihak lain dilakukan hanya dalam otorisasi yang sesuai.

**GO menuju langganan/SaaS:** minimal 3 pilot berbayar selesai dan minimal 2 membutuhkan proses yang berulang serta bersedia membayar pengulangan. Tinjau waktu dukungan sebelum menetapkan margin.

**STOP atau ubah niche:** setelah 10 percakapan yang benar-benar sesuai sasaran tidak ada komitmen berbayar; format tiap pelanggan terlalu berbeda; atau alternatif gratis sudah memenuhi kebutuhan tanpa biaya operasional berarti. Jangan menambah fitur AI sebagai pengganti bukti pembelian.

## Status bukti

- Sumber publik dan pesaing: diperiksa.
- Masalah CSV: didukung dokumentasi dan pengalaman pengguna.
- Permintaan aktif untuk penawaran ini: **belum terverifikasi**.
- Kesediaan membayar / pendapatan / pelanggan: **belum ada bukti**.
- Pesan keluar, akun layanan baru, pembelian: **tidak dilakukan oleh agen riset**.
