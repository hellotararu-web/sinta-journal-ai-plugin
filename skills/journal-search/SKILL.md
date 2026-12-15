---
name: pencari-jurnal-sinta-internasional
description: Cari artikel ilmiah dari jurnal SINTA 1-4 dan jurnal internasional, lalu verifikasi metadata dan tautan aslinya.
---

# Pencari Jurnal SINTA dan Internasional

Gunakan skill ini ketika pengguna meminta jurnal, artikel, studi literatur, referensi, sitasi, atau bukti akademik.

## Tujuan pencarian

1. Cari hasil yang relevan dengan topik dan pertanyaan penelitian.
2. Prioritaskan jurnal SINTA 1-4 sesuai permintaan pengguna.
3. Tambahkan jurnal internasional bereputasi dari pangkalan publik atau penerbit resmi.
4. Hindari klaim peringkat yang belum dapat diverifikasi.
5. Berikan metadata lengkap, DOI/URL, tahun, akses terbuka jika tersedia, dan bukti sumber.

## Urutan sumber

1. SINTA resmi: https://sinta.kemdiktisaintek.go.id/
2. SINTA Author/Journal/affiliation pages untuk memeriksa ranking dan akreditasi terbaru.
3. Crossref untuk DOI dan metadata penerbit: https://search.crossref.org/
4. OpenAlex untuk artikel, sumber, dan metadata terbuka: https://openalex.org/
5. Semantic Scholar untuk artikel dan sitasi: https://www.semanticscholar.org/
6. Google Scholar untuk penemuan, tetapi jangan jadikan sebagai satu-satunya bukti.
7. PubMed, ERIC, Scopus, atau Web of Science jika sesuai bidang dan tersedia akses.
8. Situs penerbit resmi untuk PDF, abstrak, volume, issue, dan DOI final.

## Alur kerja

1. Pecah permintaan menjadi topik, kata kunci, tahun, metode, bahasa, SINTA atau kelas internasional.
2. Gunakan variasi istilah Bahasa Indonesia dan Bahasa Inggris.
3. Jika pengguna meminta SINTA 1-4, cari jurnal pada tingkatan itu dari data SINTA resmi dan jelaskan bahwa status dapat berubah.
4. Verifikasi artikel melalui DOI atau halaman penerbit.
5. Pastikan nama penulis, judul, tahun, jurnal, volume, issue, halaman, dan DOI konsisten.
6. Bedakan artikel peer-reviewed, proceeding, preprint, skripsi, dan laporan.
7. Jika informasi tidak dapat diverifikasi, tandai sebagai "perlu verifikasi".
8. Jangan mengarang DOI, nama penulis, atau peringkat jurnal.

## Format hasil

Untuk setiap hasil, gunakan format ringkas:

- Judul:
- Penulis:
- Tahun:
- Jurnal/prosiding:
- Pangkat: SINTA 1/2/3/4 atau Internasional
- DOI/URL:
- Indeksasi/aspek kualitas yang dapat dibuktikan:
- Tautan bukti:
- Relevansi:

Di akhir hasil, sertakan:

- jumlah hasil yang benar-benar terverifikasi;
- hasil yang status SINTA-nya belum jelas;
- rentang tahun pencarian;
- singkatan/ranking yang digunakan.

## Query dan filter

Bisa menerima parameter:

```text
topik: ...
kata kunci: ...
tahun: 2020-2026
bahasa: Indonesia/Inggris
kualitas: SINTA 1 | SINTA 2 | SINTA 3 | SINTA 4 | Internasional
jumlah: ...
jenis: artikel | review | meta-analisis
akses: terbuka | semua
```

Untuk pencarian internasional, gunakan sumber seperti DOAJ, Crossref, OpenAlex, PubMed, ERIC, Scopus, dan Web of Science. Jika perlu akses internasional, utamakan data yang dapat dibuka publik.
