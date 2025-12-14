# Panduan Kontribusi

Terima kasih telah tertarik untuk berkontribusi pada Programmer Toolkit! 🎉

## Cara Berkontribusi

### 1. Fork Repository
Fork repository ini ke akun GitHub Anda.

### 2. Clone Repository
```bash
git clone https://github.com/your-username/programmer-toolkit.git
cd programmer-toolkit
```

### 3. Buat Branch
```bash
git checkout -b feature/nama-fitur-anda
```

### 4. Buat Perubahan
- Tambahkan utility function baru
- Perbaiki bug yang ada
- Perbaiki dokumentasi
- Tambahkan contoh penggunaan

### 5. Commit Perubahan
```bash
git add .
git commit -m "feat: tambahkan fungsi utility baru"
```

**Format Commit Message:**
- `feat:` untuk fitur baru
- `fix:` untuk perbaikan bug
- `docs:` untuk dokumentasi
- `style:` untuk formatting
- `refactor:` untuk refactoring
- `test:` untuk test
- `chore:` untuk maintenance

### 6. Push ke GitHub
```bash
git push origin feature/nama-fitur-anda
```

### 7. Buat Pull Request
Buka Pull Request di GitHub dengan deskripsi yang jelas tentang perubahan yang Anda buat.

## Standar Kode

### PHP
- Ikuti PSR-12 coding standard
- Gunakan type hints
- Tambahkan PHPDoc untuk semua fungsi
- Gunakan namespace `Toolkit`

### JavaScript
- Gunakan ES6+ syntax
- Tambahkan JSDoc comments
- Gunakan export/import
- Ikuti ESLint rules

### Python
- Ikuti PEP 8
- Tambahkan docstrings
- Gunakan type hints
- Tambahkan contoh penggunaan

## Menambahkan Utility Baru

1. Tambahkan fungsi di file utility yang sesuai
2. Tambahkan dokumentasi (docblock/JSDoc/docstring)
3. Tambahkan contoh penggunaan di folder `examples/`
4. Update README.md jika perlu

## Testing

Sebelum membuat PR, pastikan:
- [ ] Kode berjalan tanpa error
- [ ] Contoh penggunaan sudah ditambahkan
- [ ] Dokumentasi sudah lengkap
- [ ] Tidak ada breaking changes (atau sudah didokumentasikan)

## Pertanyaan?

Jika ada pertanyaan, silakan buat issue di GitHub atau hubungi maintainer.

Terima kasih atas kontribusinya! 🙏

