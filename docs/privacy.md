# Privasi dan penggunaan data

Dokumen ini menjelaskan perilaku demo lokal dan prosedur yang diperlukan sebelum jasa implementasi menerima data nyata. Dokumen ini bukan perjanjian pemrosesan data pelanggan.

## Demo lokal

- Jalankan demo hanya pada data yang Anda berhak proses. Contoh yang disediakan harus berupa data sintetis.
- Alur inti membaca CSV dan konfigurasi lokal, lalu menulis hasil ke direktori output yang dipilih. Tidak diperlukan akun, API AI, atau pengiriman dataset ke layanan pihak ketiga.
- Input asli dipertahankan. Hasil ekspor dan laporan dapat berisi informasi dari input; perlakukan seluruh direktori output sesuai sensitivitas input.
- HTML dihasilkan sebagai berkas laporan lokal. Periksa kebijakan ekspor formula spreadsheet dan arti jumlah baris dalam dokumentasi sebelum membukanya di aplikasi spreadsheet.
- Demo tidak otomatis menghapus input, output, salinan cadangan, atau berkas yang dibagikan pengguna. Pemilik lingkungan mengatur akses, retensi, dan penghapusan.

Jangan commit dataset nyata, hasil berisi informasi pribadi, token, atau kredensial ke GitHub. `.gitignore` membantu mencegah kesalahan biasa tetapi tidak menggantikan pemeriksaan berkas sebelum commit. Issue publik bukan tempat transfer data rahasia.

## Sebelum implementasi berbayar

Pemilik usaha dan calon pelanggan perlu menyepakati:

1. Kewenangan pelanggan menyerahkan data dan tujuan pemrosesannya.
2. Kolom yang diperlukan; hilangkan pengenal pribadi yang tidak dibutuhkan.
3. Lokasi pemrosesan, saluran transfer privat, dan siapa yang boleh mengakses.
4. Jangka retensi, penghapusan, cadangan, serta cara menangani insiden.
5. Apakah ada layanan pihak ketiga, termasuk model AI. Penggunaan layanan tersebut terhadap data nyata memerlukan kesepakatan lebih dahulu; bukan perilaku default demo.

Pemilik manusia tetap bertanggung jawab atas kontrak, persetujuan data, identitas, rekening, kewajiban pajak, dan operasi usaha. Agen AI tidak mengambil alih peran tersebut. Jangan mengirim seluruh riwayat chat atau data privat ke platform bounty atau evaluator eksternal.

## Hasil dan kepemilikan

Dataset dan hasil bisnis pelanggan tetap berada di bawah hak pelanggan atau pemegang hak terkait. Kode demo publik mengikuti LICENSE MIT dalam repositori. Hak atas kode kustom, format internal, dan dependensi harus dinyatakan dalam kesepakatan implementasi; jangan mengasumsikan semua kode menjadi eksklusif atau semua data boleh dipublikasikan.

## English summary

The core demo processes files locally without an AI API or dataset upload. Outputs may contain input data and need the same protection. It does not automatically delete files. Use synthetic data in public issues and GitHub commits. Before any real customer data is accepted, agree on authorization, minimum necessary fields, private transfer, access, retention, deletion, and any third-party processing. Public demo code follows the repository's MIT license; custom-work rights must be agreed separately.
