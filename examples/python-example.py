#!/usr/bin/env python3
"""
Contoh penggunaan Python Helper Utilities
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python-utils'))

from helpers import (
    slugify, camel_case, snake_case, truncate, random_string,
    chunk_list, flatten, unique, group_by, pluck,
    format_date, time_ago, is_weekend, add_days,
    validate_email, validate_phone, validate_url,
    get_file_extension, format_file_size,
    generate_uuid, mask_data, sanitize
)
from datetime import datetime, timedelta

print("=== Python Helper Examples ===\n")

# String Utilities
print("1. String Utilities:")
print(f"   Slugify: {slugify('Hello World!')}")
print(f"   CamelCase: {camel_case('hello-world')}")
print(f"   SnakeCase: {snake_case('HelloWorld')}")
print(f"   Truncate: {truncate('This is a very long string', 10)}")
print(f"   Random String: {random_string(10)}\n")

# Array Utilities
print("2. Array Utilities:")
arr = [1, 2, 3, 4, 5, 6, 7, 8]
print(f"   Chunk List: {chunk_list(arr, 3)}")
print(f"   Unique: {unique([1, 2, 2, 3, 3, 4])}")
print(f"   Flatten: {flatten([[1, 2], [3, [4, 5]]])}\n")

# Group By Example
print("3. Group By:")
users = [
    {'name': 'John', 'role': 'admin'},
    {'name': 'Jane', 'role': 'user'},
    {'name': 'Bob', 'role': 'admin'},
]
print(f"   Grouped by role: {group_by(users, 'role')}")
print(f"   Pluck names: {pluck(users, 'name')}\n")

# Date Utilities
print("4. Date Utilities:")
print(f"   Format Date: {format_date('2024-01-01', '%d/%m/%Y')}")
print(f"   Time Ago: {time_ago(datetime.now() - timedelta(hours=2))}")
print(f"   Is Weekend: {is_weekend('2024-01-06')}")
print(f"   Add Days: {add_days('2024-01-01', 7)}\n")

# Validation
print("5. Validation:")
print(f"   Email Valid: {validate_email('test@example.com')}")
print(f"   Phone Valid: {validate_phone('081234567890')}")
print(f"   URL Valid: {validate_url('https://example.com')}\n")

# File Utilities
print("6. File Utilities:")
print(f"   File Extension: {get_file_extension('document.pdf')}")
print(f"   File Size: {format_file_size(1024000)}\n")

# Other Utilities
print("7. Other Utilities:")
print(f"   UUID: {generate_uuid()}")
print(f"   Mask Data: {mask_data('081234567890', 3)}")
print(f"   Sanitize: {sanitize('<script>alert(\"xss\")</script>')}")

