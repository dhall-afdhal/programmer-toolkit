"""
Python Utility Functions
Kumpulan fungsi utility untuk Python

@version 1.0.0
"""

import re
import random
import string
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional


def slugify(text: str, separator: str = '-') -> str:
    """
    Convert string to URL-friendly slug
    
    Args:
        text: String to convert
        separator: Separator character
        
    Returns:
        Slugified string
    """
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', separator, text)
    return text.strip(separator)


def camel_case(text: str) -> str:
    """
    Convert string to camelCase
    
    Args:
        text: String to convert
        
    Returns:
        CamelCase string
    """
    words = re.split(r'[-_\s]+', text)
    return words[0].lower() + ''.join(word.capitalize() for word in words[1:])


def snake_case(text: str) -> str:
    """
    Convert string to snake_case
    
    Args:
        text: String to convert
        
    Returns:
        Snake_case string
    """
    text = re.sub(r'([A-Z])', r'_\1', text)
    text = text.lower().strip('_')
    return re.sub(r'[-\s]+', '_', text)


def truncate(text: str, length: int = 100, suffix: str = '...') -> str:
    """
    Truncate string with ellipsis
    
    Args:
        text: String to truncate
        length: Maximum length
        suffix: Suffix to append
        
    Returns:
        Truncated string
    """
    if len(text) <= length:
        return text
    return text[:length] + suffix


def random_string(length: int = 10, chars: str = None) -> str:
    """
    Generate random string
    
    Args:
        length: Length of string
        chars: Character set to use
        
    Returns:
        Random string
    """
    if chars is None:
        chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


def chunk_list(lst: List[Any], size: int) -> List[List[Any]]:
    """
    Split list into chunks
    
    Args:
        lst: List to chunk
        size: Size of each chunk
        
    Returns:
        List of chunks
    """
    return [lst[i:i + size] for i in range(0, len(lst), size)]


def flatten(lst: List[Any]) -> List[Any]:
    """
    Flatten nested list
    
    Args:
        lst: List to flatten
        
    Returns:
        Flattened list
    """
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def unique(lst: List[Any]) -> List[Any]:
    """
    Get unique values from list
    
    Args:
        lst: List to get unique values from
        
    Returns:
        List of unique values
    """
    return list(dict.fromkeys(lst))


def group_by(lst: List[Dict], key: str) -> Dict[str, List[Dict]]:
    """
    Group list by key
    
    Args:
        lst: List to group
        key: Key to group by
        
    Returns:
        Grouped dictionary
    """
    result = {}
    for item in lst:
        group_key = item.get(key)
        if group_key not in result:
            result[group_key] = []
        result[group_key].append(item)
    return result


def pluck(lst: List[Dict], key: str) -> List[Any]:
    """
    Extract values by key from list of dictionaries
    
    Args:
        lst: List of dictionaries
        key: Key to extract
        
    Returns:
        List of values
    """
    return [item.get(key) for item in lst if key in item]


def format_date(date: str, format_str: str = '%Y-%m-%d') -> str:
    """
    Format date string
    
    Args:
        date: Date string or datetime object
        format_str: Format string
        
    Returns:
        Formatted date string
    """
    if isinstance(date, str):
        date = datetime.strptime(date, '%Y-%m-%d')
    return date.strftime(format_str)


def time_ago(timestamp: datetime) -> str:
    """
    Get human readable time difference
    
    Args:
        timestamp: Datetime to compare
        
    Returns:
        Human readable time difference
    """
    now = datetime.now()
    diff = now - timestamp
    
    if diff.total_seconds() < 60:
        return 'baru saja'
    elif diff.total_seconds() < 3600:
        minutes = int(diff.total_seconds() / 60)
        return f'{minutes} menit yang lalu'
    elif diff.total_seconds() < 86400:
        hours = int(diff.total_seconds() / 3600)
        return f'{hours} jam yang lalu'
    elif diff.total_seconds() < 604800:
        days = int(diff.total_seconds() / 86400)
        return f'{days} hari yang lalu'
    else:
        return format_date(timestamp, '%d/%m/%Y')


def is_weekend(date: str) -> bool:
    """
    Check if date is weekend
    
    Args:
        date: Date string
        
    Returns:
        True if weekend
    """
    if isinstance(date, str):
        date = datetime.strptime(date, '%Y-%m-%d')
    return date.weekday() >= 5


def add_days(date: str, days: int) -> str:
    """
    Add days to date
    
    Args:
        date: Date string
        days: Number of days to add
        
    Returns:
        New date string
    """
    if isinstance(date, str):
        date = datetime.strptime(date, '%Y-%m-%d')
    new_date = date + timedelta(days=days)
    return new_date.strftime('%Y-%m-%d')


def validate_email(email: str) -> bool:
    """
    Validate email address
    
    Args:
        email: Email to validate
        
    Returns:
        True if valid email
    """
    pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """
    Validate phone number (Indonesian format)
    
    Args:
        phone: Phone number to validate
        
    Returns:
        True if valid phone
    """
    cleaned = re.sub(r'\D', '', phone)
    return bool(re.match(r'^(08|62)[0-9]{9,12}$', cleaned))


def validate_url(url: str) -> bool:
    """
    Validate URL
    
    Args:
        url: URL to validate
        
    Returns:
        True if valid URL
    """
    pattern = r'^https?://(?:[-\w.])+(?:[:\d]+)?(?:/(?:[\w/_.])*)?(?:\?(?:[\w&=%.])*)?(?:#(?:\w)*)?$'
    return bool(re.match(pattern, url))


def get_file_extension(filename: str) -> str:
    """
    Get file extension
    
    Args:
        filename: File name
        
    Returns:
        File extension
    """
    return filename.split('.')[-1].lower() if '.' in filename else ''


def format_file_size(bytes: int, precision: int = 2) -> str:
    """
    Format file size to human readable
    
    Args:
        bytes: File size in bytes
        precision: Number of decimal places
        
    Returns:
        Formatted file size
    """
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    bytes = max(bytes, 0)
    pow = 0
    if bytes > 0:
        pow = int((bytes).bit_length() - 1) // 10
    pow = min(pow, len(units) - 1)
    bytes /= (1 << (pow * 10))
    return f'{bytes:.{precision}f} {units[pow]}'


def generate_uuid() -> str:
    """
    Generate UUID v4
    
    Returns:
        UUID string
    """
    import uuid
    return str(uuid.uuid4())


def mask_data(data: str, visible_chars: int = 3) -> str:
    """
    Mask sensitive data
    
    Args:
        data: Data to mask
        visible_chars: Number of visible characters
        
    Returns:
        Masked string
    """
    if len(data) <= visible_chars * 2:
        return '*' * len(data)
    
    start = data[:visible_chars]
    end = data[-visible_chars:]
    masked = '*' * (len(data) - (visible_chars * 2))
    
    return start + masked + end


def sanitize(text: str) -> str:
    """
    Sanitize input string
    
    Args:
        text: Text to sanitize
        
    Returns:
        Sanitized string
    """
    import html
    return html.escape(text.strip())

