# Alur pembayaran pilot CSV Ops

Pemeriksaan sumber: **28 November 2026 (WIB)**. Status: **SOP dan rancangan invoice siap; pembayaran belum diaktifkan.** Tidak ada akun baru, invoice terkirim, checkout live, pembelian, atau transaksi yang dibuat oleh riset ini. Identitas penjual, negara domisili/bisnis, rekening penerima, status pajak, dan akun pembayaran belum diverifikasi. Bagian Indonesia berikut berlaku hanya jika pemilik memang beroperasi dari Indonesia.

## Jalur yang dipilih

**Pisahkan asal calon pembeli.** Invoice PayPal atau transfer langsung di bawah ini hanya untuk pembeli langsung yang diperoleh secara sah di luar marketplace. Calon pembeli yang ditemukan di Upwork, Freelancer, atau Fiverr tetap memakai komunikasi, kontrak, milestone/order, dan pembayaran platform sesuai aturannya. Jangan memindahkan calon pembeli marketplace ke issue GitHub atau invoice eksternal. Lihat [rencana akuisisi](first-buyer-plan.md).

**Utama: invoice PayPal dalam USD, jika akun penjual yang sah sudah terverifikasi dan dapat menerima pembayaran komersial.** Cocok untuk pilot jasa internasional US$250 tanpa membangun checkout sendiri. PayPal Invoicing tidak memiliki biaya setup/bulanan; fitur dan opsi bayar dapat berbeda per pasar/akun. Ketersediaan pembayaran kartu tanpa akun PayPal tidak dijanjikan untuk semua pembeli. [Sumber resmi](https://www.paypal.com/id/cshelp/article/how-much-does-it-cost-to-use-paypal-invoicing-help311?locale.x=en_ID)

**Fallback: invoice tertulis + transfer ke rekening yang sah untuk kegiatan usaha pemilik**, jika bank dan pembeli mendukung transfer tersebut. Pemilik harus memperoleh instruksi penerimaan, nama penerima, mata uang, biaya, dan kurs dari bank/penyedia terlebih dahulu. Detail rekening hanya diberikan melalui saluran privat kepada pembeli yang setuju; jangan dipublikasikan di GitHub. Jangan mengklaim transfer akan diterima dalam USD atau bebas biaya tanpa konfirmasi bank. Pilihan ini adalah rancangan operasional, bukan rekening atau layanan yang telah diaktifkan.

Belum ada bukti bahwa pemilik memiliki akun PayPal, rekening usaha, atau kanal live. Sebelum mengundang pembeli membayar, pemilik perlu mengonfirmasi kanal yang benar-benar dapat menerima dan menarik dana. Tidak perlu mengirim sandi, OTP, token, foto identitas, atau data rekening ke issue publik maupun chat AI.

## Perbandingan dan batas ketersediaan

| Jalur | Temuan sumber primer | Keputusan untuk pilot |
| --- | --- | --- |
| PayPal invoice | Invoice komersial tersedia pada situs Indonesia; tanpa biaya setup/bulanan. Verifikasi akun/identitas dan kemampuan menerima/menarik dana perlu diselesaikan pemilik. | Pilihan pertama bersyarat akun siap. Jangan memakai Friends & Family untuk pembayaran jasa atau meminta buyer menandai jasa sebagai hadiah. |
| Xendit Payment Link | Kanal kartu Indonesia memakai IDR dan settlement IDR; kartu asing memerlukan persetujuan. Dokumen Indonesia terbaru menyatakan Individuals/Sole Proprietors hanya untuk sub-account; individu Indonesia tidak dapat mengaktifkan kartu menurut Help Center. | Bukan jalan pintas bagi freelancer tanpa entitas/struktur yang memenuhi syarat. Gunakan hanya setelah bentuk bisnis, akun live, kanal kartu asing, tarif, dan rekening settlement disetujui Xendit. |
| Wise Business | Dokumen khusus Indonesia saat diperiksa menyatakan onboarding untuk freelancer; memerlukan data bisnis, identitas berfoto dan selfie. Akun personal beralamat Indonesia tidak dapat lagi menahan saldo. | Jangan menjanjikan akun penerima USD atau saldo multivaluta. Fitur penerimaan USD bagi akun bisnis pemilik belum diverifikasi. Pembeli boleh menilai transfer melalui penyedianya ke rekening sah penjual, tetapi kemampuan/biayanya harus diperiksa sendiri. |
| Merchant of record | Lemon Squeezy melarang jasa, termasuk pengembangan web/konsultasi. Paddle menyatakan bisnis utama jasa manusia tidak cocok dan membatasi jasa yang tidak terkait penawaran software. | Jangan menyamarkan jasa kustom sebagai lisensi software untuk melewati syarat platform. Tidak dipilih sebagai checkout pilot ini. |

Sumber: [PayPal invoice](https://www.paypal.com/id/business/accept-payments/invoice?locale.x=en_ID), [verifikasi PayPal](https://www.paypal.com/id/cshelp/article/bagaimana-cara-memverifikasi-rekening-paypal-saya-help434?locale.x=id_ID), [identitas PayPal](https://www.paypal.com/id/cshelp/article/how-do-i-confirm-my-identity-cip-help606?locale.x=en_ID), [dokumen Xendit Indonesia](https://docs.xendit.co/docs/indonesia-business-documents), [eligibility kartu Xendit](https://help.xendit.co/hc/id/articles/14828007484953-Apakah-bisnis-saya-dapat-mengaktifkan-metode-pembayaran-Kartu), [mata uang kartu Xendit](https://help.xendit.co/hc/en-us/articles/360037889471-Can-I-charge-using-USD-or-other-currency-in-card-payment), [Wise Business Indonesia](https://wise.com/help/articles/3BQmjvNODjPGKkmIUx5dsR/how-do-i-verify-my-business-in-indonesia), [Wise personal Indonesia](https://wise.com/help/articles/7GuCMPA7SYaX3NFgM3uxgp/changes-to-the-multi-currency-account-for-customers-in-indonesia), [Lemon Squeezy prohibited services](https://docs.lemonsqueezy.com/help/getting-started/prohibited-products), [Paddle AUP](https://www.paddle.com/help/start/intro-to-paddle/what-am-i-not-allowed-to-sell-on-paddle).

## Biaya dan nilai bersih

Snapshot tarif PayPal Indonesia yang diperiksa: kategori international commercial untuk pasangan pasar yang masuk “all other markets” mencantumkan **4,40% + biaya tetap US$0,30** bila menerima USD. Untuk US$250, ilustrasinya **US$11,30 biaya penerimaan dan US$238,70 tersisa sebelum kurs, penarikan, pajak, atau biaya lain**. Akun, produk, negara pembeli, dan perubahan tarif dapat menghasilkan biaya berbeda; periksa tarif/preview nyata sebelum menagih. Biaya penerimaan awal tidak dikembalikan pada refund komersial. [Tarif resmi PayPal ID](https://www.paypal.com/id/business/paypal-business-fees?locale.x=en_ID)

Halaman harga Xendit terkini menampilkan kartu Indonesia Visa/Mastercard/JCB **2,90% + Rp2.000**, serta **processing fee Rp4.000**. Jangan memakai artikel lama yang menyebut hanya komponen pertama sebagai biaya all-in. Pajak, kontrak, kanal, settlement dan biaya lain harus dikonfirmasi pada dashboard/penawaran merchant; tidak ada estimasi net IDR tanpa nominal IDR yang disepakati. [Harga resmi](https://www.xendit.co/en-id/pricing/)

Penjual menyerap biaya pemrosesan dalam harga jasa yang disepakati. Jangan menambahkan surcharge atau selisih kurs tersembunyi. Pajak yang memang berlaku harus ditentukan dan ditampilkan sebelum pembeli menyetujui jumlah akhir. Harga US$250 adalah harga penawaran, bukan janji net income US$250. Untuk invoice IDR, sepakati nominal IDR, sumber/waktu kurs, dan masa berlaku penawaran sebelum pembayaran; jumlah USD pada tagihan bank pembeli dapat berbeda.

## SOP dari minat sampai penerimaan

1. **Kualifikasi tanpa data nyata.** Gunakan form pilot GitHub dengan masalah, nama kolom, data sintetis, frekuensi, dan volume. Jangan meminta detail pembayaran sebelum kebutuhan dan lingkup cocok.
2. **Kesepakatan tertulis privat.** Catat satu schema, aturan, arti setiap baris/kunci, ukuran maksimum yang diuji, lingkungan eksekusi, hasil yang diserahkan, jadwal, satu putaran koreksi, kriteria penerimaan, hak kode kustom, dan pengelolaan data. Demo MIT tetap gratis. Pembayaran tidak membeli hak eksklusif atas demo publik.
3. **Konfirmasi kanal penjual siap.** Pemilik memverifikasi akun, identitas, rekening penarikan dan kewajiban bisnisnya langsung pada penyedia. Akun test, janji onboarding, atau halaman invoice kosong bukan bukti penerimaan pembayaran sudah aktif. Xendit menyebut proses verifikasi dapat memerlukan sekitar 14 hari kerja setelah dokumen lengkap; jangan menjanjikan aktivasi segera. [Onboarding Xendit](https://docs.xendit.co/v1/docs/create-account)
4. **Buat invoice satu kali US$250 setelah buyer setuju.** Gunakan transaksi jasa komersial. Invoice belum dikirim oleh SOP ini. Nomor invoice harus unik, data penjual/pembeli sah, jumlah akhir dan jatuh tempo jelas. Pemilik menyetujui pengiriman invoice sebenarnya; jangan mengirim tagihan kepada prospek yang belum setuju membeli.
5. **Verifikasi pembayaran pada dashboard resmi.** Cocokkan nomor invoice, pembayar, mata uang, gross, biaya, dan status pembayaran. Screenshot/email pembeli saja tidak cukup. Dana “pending/on hold” tidak dianggap sudah bebas ditarik; jangan menjanjikan waktu pencairan. Catat apakah pekerjaan boleh dimulai pada status tertentu sesuai kesepakatan.
6. **Kerjakan sesuai lingkup dan simpan bukti.** Simpan versi schema, hasil tes, bukti serah-terima dan komunikasi. Jangan menyimpan nomor kartu, CVV, OTP, atau kredensial buyer. Pemrosesan data riil memerlukan izin dan saluran privat yang disepakati.
7. **Uji penerimaan dan satu koreksi.** Buyer memeriksa fixture yang disetujui, jumlah baris, alasan karantina, input tidak berubah dan cara menjalankan ulang. Jangan mengarang acceptance atau menganggap diam sebagai persetujuan tanpa ketentuan yang sah dan disepakati.
8. **Tutup invoice dan pembukuan.** Catat pembayaran, fee, FX/penarikan jika terjadi, refund jika ada, serta status delivery/acceptance. Perlakuan pajak mengikuti keadaan penjual/buyer dan kewajiban yang berlaku; gateway tidak otomatis menyelesaikan pajak usaha pemilik.

Pembagian 50%/50% dapat ditawarkan bila buyer memerlukannya, tetapi bukan default yang sudah disetujui: nominal, milestone dan jadwal harus tertulis; dua pembayaran juga dapat menambah dua biaya tetap. Jangan mengaktifkan recurring billing untuk pilot sekali bayar.

## Rancangan invoice yang perlu diisi pemilik

```text
Invoice number: [unique sequential number]
Seller legal name and contact: [owner-provided; private invoice only]
Buyer legal name and billing contact: [buyer-provided after purchase consent]
Issue date / due date: [agreed]
Currency: USD
Description: CSV Ops fixed-scope implementation pilot — one agreed CSV schema
Scope reference: [dated written scope / acceptance fixture reference]
Quantity: 1
Service subtotal: US$250.00
Applicable tax: [determine before buyer consent; do not assume zero]
Final total: [agreed displayed total]
Payment method: [verified commercial invoice link or agreed bank instructions]
Delivery timing: [agreed after schema, volume and environment review]
Included correction: one round against agreed acceptance criteria
Cancellation/refund terms: [agreed before payment, subject to law and provider rules]
```

Jangan menaruh template berplaceholder ini di depan buyer sebagai invoice live atau mengarang nomor pajak, nama hukum, email penjual, rekening, maupun tautan checkout.

## Refund dan sengketa

Usulan kebijakan untuk disepakati: pembatalan sebelum pekerjaan dimulai mendapat refund penuh; setelah mulai, bagian pekerjaan yang belum dilakukan ditangani sesuai kesepakatan tertulis dan hak wajib pembeli. Jika penjual gagal menyerahkan lingkup yang disepakati, tawarkan koreksi yang termasuk atau penyelesaian/refund yang sah. Tidak ada klausul blanket “non-refundable” yang menghapus hak hukum atau hak sengketa penyedia. Biaya penyedia/kurs dapat menjadi beban penjual; jangan memotong refund sepihak karena fee tanpa dasar yang sah dan disepakati.

Pemilik mengesahkan refund/transaksi keuangan sebenarnya di penyedia. Kode status lokal bukan instruksi untuk memindahkan dana otomatis. Simpan bukti layanan; jangan menjanjikan Seller Protection atau kemenangan chargeback tanpa konfirmasi eligibility transaksi. Gunakan fungsi refund transaksi asal, bukan permintaan transfer baru ke rekening lain.

## Status dan anggaran

Siap: pilihan kanal bersyarat, SOP, rancangan invoice, daftar pemeriksaan dan kebijakan refund usulan. **Belum siap live:** identitas/bisnis, akun penerima, KYC, rekening penarikan, tarif aktual, pajak, invoice buyer dan checkout aktif belum diverifikasi.

Biaya baru riset/persiapan: **Rp0**; batas anggaran **Rp2.000.000**. Tidak perlu membeli hosting atau integrasi checkout sebelum transaksi pertama. Biaya pembayaran yang kelak dipotong dari transaksi adalah biaya usaha nyata dan harus dicatat terpisah dari omzet. Jangan menjalankan pembayaran percobaan memakai dana nyata, mendaftar akun, menerima perjanjian, atau membeli layanan atas dasar dokumen ini saja.
