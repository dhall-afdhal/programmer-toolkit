<?php
/**
 * Contoh penggunaan PHP Helper Utilities
 */

require_once __DIR__ . '/../php-utils/Helper.php';

use Toolkit\Helper;

echo "=== PHP Helper Examples ===\n\n";

// String Utilities
echo "1. String Utilities:\n";
echo "   Slugify: " . Helper::slugify("Hello World!") . "\n";
echo "   CamelCase: " . Helper::camelCase("hello-world") . "\n";
echo "   SnakeCase: " . Helper::snakeCase("HelloWorld") . "\n";
echo "   Truncate: " . Helper::truncate("This is a very long string", 10) . "\n";
echo "   Random String: " . Helper::randomString(10) . "\n\n";

// Array Utilities
echo "2. Array Utilities:\n";
$array = [1, 2, 3, 4, 5, 6, 7, 8];
echo "   Chunk Array: " . print_r(Helper::chunkArray($array, 3), true) . "\n";
echo "   Unique: " . print_r(Helper::unique([1, 2, 2, 3, 3, 4]), true) . "\n\n";

// Date Utilities
echo "3. Date Utilities:\n";
echo "   Format Date: " . Helper::formatDate('2024-01-01', 'd/m/Y') . "\n";
echo "   Time Ago: " . Helper::timeAgo(strtotime('-2 hours')) . "\n";
echo "   Is Weekend: " . (Helper::isWeekend('2024-01-06') ? 'Yes' : 'No') . "\n";
echo "   Add Days: " . Helper::addDays('2024-01-01', 7) . "\n\n";

// Validation
echo "4. Validation:\n";
echo "   Email Valid: " . (Helper::validateEmail('test@example.com') ? 'Yes' : 'No') . "\n";
echo "   Phone Valid: " . (Helper::validatePhone('081234567890') ? 'Yes' : 'No') . "\n";
echo "   URL Valid: " . (Helper::validateURL('https://example.com') ? 'Yes' : 'No') . "\n\n";

// File Utilities
echo "5. File Utilities:\n";
echo "   File Extension: " . Helper::getFileExtension('document.pdf') . "\n";
echo "   File Size: " . Helper::formatFileSize(1024000) . "\n\n";

// Other Utilities
echo "6. Other Utilities:\n";
echo "   UUID: " . Helper::generateUUID() . "\n";
echo "   Mask Data: " . Helper::maskData('081234567890', 3) . "\n";
echo "   Sanitize: " . Helper::sanitize('<script>alert("xss")</script>') . "\n";

