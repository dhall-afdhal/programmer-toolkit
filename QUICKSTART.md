# 🚀 Quick Start Guide

Panduan cepat untuk mulai menggunakan Programmer Toolkit.

## Instalasi Cepat

### PHP
```php
<?php
require_once 'php-utils/Helper.php';
use Toolkit\Helper;

// Langsung bisa digunakan!
$slug = Helper::slugify("Hello World!");
```

### JavaScript
```javascript
// ES6 Modules
import { formatDate, validateEmail } from './js-utils/utils.js';

// Langsung bisa digunakan!
const date = formatDate(new Date());
const isValid = validateEmail('test@example.com');
```

### Python
```python
from python_utils.helpers import slugify, validate_email

# Langsung bisa digunakan!
slug = slugify("Hello World!")
is_valid = validate_email('test@example.com')
```

## Fungsi Paling Sering Digunakan

### 1. String Manipulation
```php
// PHP
Helper::slugify("Hello World!") // "hello-world"
Helper::camelCase("hello-world") // "helloWorld"
```

```javascript
// JavaScript
slugify("Hello World!") // "hello-world"
camelCase("hello-world") // "helloWorld"
```

```python
# Python
slugify("Hello World!") # "hello-world"
camel_case("hello-world") # "helloWorld"
```

### 2. Validation
```php
// PHP
Helper::validateEmail('test@example.com') // true
Helper::validatePhone('081234567890') // true
```

```javascript
// JavaScript
validateEmail('test@example.com') // true
validatePhone('081234567890') // true
```

### 3. Date Formatting
```php
// PHP
Helper::formatDate('2024-01-01', 'd/m/Y') // "01/01/2024"
Helper::timeAgo(strtotime('-2 hours')) // "2 jam yang lalu"
```

```javascript
// JavaScript
formatDate(new Date(), 'DD/MM/YYYY') // "01/01/2024"
timeAgo(new Date(Date.now() - 3600000)) // "1 jam yang lalu"
```

### 4. Array Utilities
```php
// PHP
Helper::chunkArray([1,2,3,4,5], 2) // [[1,2], [3,4], [5]]
Helper::unique([1,2,2,3,3,4]) // [1,2,3,4]
```

```javascript
// JavaScript
chunkArray([1,2,3,4,5], 2) // [[1,2], [3,4], [5]]
unique([1,2,2,3,3,4]) // [1,2,3,4]
```

## Tips & Trik

1. **Import hanya yang dibutuhkan** - Untuk performa lebih baik
2. **Lihat contoh** - Folder `examples/` berisi banyak contoh
3. **Baca dokumentasi** - Setiap fungsi punya dokumentasi lengkap
4. **Kontribusi** - Jika ada fungsi yang kurang, silakan tambahkan!

## Next Steps

- 📖 Baca [README.md](README.md) untuk dokumentasi lengkap
- 💡 Lihat [examples/](examples/) untuk contoh penggunaan
- 🤝 Baca [CONTRIBUTING.md](CONTRIBUTING.md) untuk berkontribusi

Happy Coding! 🎉

