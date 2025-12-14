# 🛠️ Programmer Toolkit

Koleksi lengkap utility functions, code snippets, dan helper tools untuk mempercepat pengembangan aplikasi. Toolkit ini berisi berbagai fungsi yang sering digunakan dalam pemrograman sehari-hari.

## 📋 Daftar Isi

- [Fitur](#-fitur)
- [Instalasi](#-instalasi)
- [Penggunaan](#-penggunaan)
- [Utility Functions](#-utility-functions)
- [Kontribusi](#-kontribusi)
- [Developer](#-developer)
- [Lisensi & Hak Cipta](#-lisensi--hak-cipta)

## ✨ Fitur

### 🔧 PHP Utilities
- String manipulation helpers
- Array utilities
- Date & Time helpers
- Validation functions
- File handling utilities
- Database helpers

### 🟨 JavaScript Utilities
- DOM manipulation helpers
- Async/await utilities
- Form validation
- LocalStorage helpers
- API request helpers
- Date formatting

### 🐍 Python Utilities
- Data processing helpers
- File operations
- String utilities
- List/dict helpers
- Date utilities

### 📱 CSS Utilities
- Responsive helpers
- Animation utilities
- Layout helpers
- Color utilities

## 🚀 Instalasi

### PHP
```bash
# Copy file yang dibutuhkan ke project Anda
cp -r php-utils/Helper.php /path/to/your/project/
```

### JavaScript
```bash
# Install via npm (jika tersedia)
npm install programmer-toolkit

# Atau copy file langsung
cp -r js-utils/utils.js /path/to/your/project/
```

### Python
```bash
# Copy file yang dibutuhkan
cp -r python-utils/helpers.py /path/to/your/project/
```

## 📖 Penggunaan

### PHP Example
```php
<?php
require_once 'php-utils/Helper.php';

use Toolkit\Helper;

// String manipulation
$slug = Helper::slugify("Hello World!"); // "hello-world"

// Array utilities
$array = [1, 2, 3, 4, 5];
$chunked = Helper::chunkArray($array, 2); // [[1,2], [3,4], [5]]

// Date formatting
$formatted = Helper::formatDate('2024-01-01', 'd/m/Y'); // "01/01/2024"
```

### JavaScript Example
```javascript
import { formatDate, debounce, validateEmail } from './js-utils/utils.js';

// Date formatting
const formatted = formatDate(new Date(), 'DD/MM/YYYY');

// Debounce function
const debouncedSearch = debounce((query) => {
  console.log('Searching:', query);
}, 300);

// Email validation
if (validateEmail('user@example.com')) {
  console.log('Valid email');
}
```

### Python Example
```python
from python_utils.helpers import slugify, chunk_list, format_date

# String manipulation
slug = slugify("Hello World!")  # "hello-world"

# List utilities
my_list = [1, 2, 3, 4, 5]
chunked = chunk_list(my_list, 2)  # [[1,2], [3,4], [5]]

# Date formatting
formatted = format_date('2024-01-01', '%d/%m/%Y')  # "01/01/2024"
```

## 🎯 Utility Functions

### String Utilities
- `slugify()` - Convert string to URL-friendly slug
- `camelCase()` - Convert to camelCase
- `snakeCase()` - Convert to snake_case
- `truncate()` - Truncate string with ellipsis
- `randomString()` - Generate random string

### Array/List Utilities
- `chunkArray()` - Split array into chunks
- `flatten()` - Flatten nested array
- `unique()` - Get unique values
- `groupBy()` - Group array by key
- `pluck()` - Extract values by key

### Date Utilities
- `formatDate()` - Format date string
- `timeAgo()` - Human readable time difference
- `isWeekend()` - Check if date is weekend
- `addDays()` - Add days to date

### Validation Utilities
- `validateEmail()` - Email validation
- `validatePhone()` - Phone number validation
- `validateURL()` - URL validation
- `validateNIK()` - Indonesian NIK validation

### File Utilities
- `readFile()` - Read file safely
- `writeFile()` - Write file safely
- `getFileExtension()` - Get file extension
- `formatFileSize()` - Format bytes to human readable

## 🤝 Kontribusi

Kontribusi sangat diterima! Silakan:

1. Fork repository ini
2. Buat branch untuk fitur baru (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan Anda (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buka Pull Request

## 📝 Lisensi

Proyek ini menggunakan lisensi MIT. Lihat file [LICENSE](LICENSE) untuk detail lebih lanjut.

---

## 👨‍💻 Developer

**👨‍💻 Developer:** Afdhal

**🏢 Organization:** DHA Production

---

### 💬 Follow & Support

<a href="https://github.com/dhall-afdhal">
  <img src="https://img.shields.io/github/followers/dhall-afdhal?label=Follow&style=social" alt="Follow on GitHub">
</a>

<br><br>

<blockquote>

✨ Jika kamu menyukai proyek ini, jangan lupa untuk memberi ⭐ <b>Star</b> dan <b>Follow</b> <a href="https://github.com/dhall-afdhal">@dhall-afdhal</a> agar tidak ketinggalan update terbaru!

</blockquote>

---

## 🪪 Lisensi & Hak Cipta

<div align="center">

<h2>🪪 Lisensi & Hak Cipta</h2>

<p>

© <b>2020 - 2025</b> <a href="https://github.com/dhall-afdhal"><b>𝘈𝘧𝘥𝘩𝘢𝘭 & 𝘋𝘏𝘈 𝘗𝘳𝘰𝘥𝘶𝘤𝘵𝘪𝘰𝘯</b></a> — All rights reserved.

</p>

<blockquote>

🧠 <i>Diciptakan dengan semangat belajar, keamanan, dan inovasi oleh Afdhal.</i><br>

💻 <i>Powered by <b>Modern Web Technologies</b> — JavaScript ES6+, SVG, CSS3 Animations.</i>

</blockquote>

</div>

---

<div align="center">

**⭐ Jika proyek ini membantu Anda, jangan lupa berikan Star! ⭐**  

Made with ❤️ by <a href="https://github.com/dhall-afdhal">Afdhal</a> | DHA Production

</div>

---

**Happy Coding! 🚀**

