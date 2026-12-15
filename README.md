# Pencarian Jurnal SINTA dan Internasional untuk Claude dan ChatGPT

Repository ini menyediakan paket plugin Claude dan konfigurasi GPT untuk mencari serta memverifikasi artikel dari jurnal SINTA 1-4 dan sumber internasional.

## Paket tersedia

- `dist/claude-sinta-journal-plugin.zip`
- `dist/chatgpt-sinta-journal-gpt.zip`

## Instalasi Claude

1. Jalankan `python3 scripts/build_packages.py`.
2. Unggah `dist/claude-sinta-journal-plugin.zip` sebagai plugin atau skill Claude.
3. Pastikan paket berisi:
   - `.claude-plugin/plugin.json`
   - `skills/journal-search/SKILL.md`

## Instalasi ChatGPT

1. Jalankan `python3 scripts/build_packages.py`.
2. Buka ChatGPT dan buat GPT baru.
3. Salin isi `gpt/instructions.md` ke bagian Instructions.
4. Unggah `gpt/knowledge/sources.md` sebagai Knowledge.
5. Gunakan starter dari `gpt/gpt-config.json`.

## Contoh perintah

```text
Cari 20 artikel SINTA 2-4 tahun 2020-2026 tentang pemanfaatan AI
untuk deteksi dini stunting. Susun tabel dengan penulis, tahun, metode,
temuan, DOI/URL, dan bukti status SINTA.
```

## Prinsip

Status jurnal SINTA dapat berubah. Peringkat harus diperiksa melalui portal SINTA resmi pada tanggal pencarian. DOI, nama penulis, dan metadata artikel harus diverifikasi melalui situs penerbit atau pangkalan bibliografi.
