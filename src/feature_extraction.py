from collections import Counter
from math import log2
import re
from urllib.parse import parse_qsl, urlparse

def extract_url_features(url):
    """
    Extract the URL features expected by the trained classifier.
    """
    if not url or not isinstance(url, str):
        return None

    parsed = urlparse(url)
    hostname = (parsed.hostname or '').lower().rstrip('.')
    labels = hostname.split('.') if hostname else []
    tld = labels[-1] if labels else ''
    domain_name = labels[-2] if len(labels) > 1 else hostname
    tokens = re.findall(r'[a-z0-9]+', url.lower())
    counts = Counter(url)
    entropy = -sum(
        (count / len(url)) * log2(count / len(url))
        for count in counts.values()
    ) if url else 0.0
    filename = parsed.path.rsplit('/', 1)[-1].lower()

    return {
        'url_length': len(url),
        'has_ip_address': int(
            re.fullmatch(r'(?:\d{1,3}\.){3}\d{1,3}', hostname) is not None
        ),
        'dot_count': url.count('.'),
        'https_flag': int(parsed.scheme.lower() == 'https'),
        'url_entropy': entropy,
        'token_count': len(tokens),
        'subdomain_count': max(len(labels) - 2, 0),
        'query_param_count': len(parse_qsl(parsed.query, keep_blank_values=True)),
        'tld_length': len(tld),
        'path_length': len(parsed.path),
        'has_hyphen_in_domain': int('-' in hostname),
        'number_of_digits': sum(char.isdigit() for char in url),
        'tld_popularity': int(
            tld in {'com', 'org', 'net', 'edu', 'gov', 'mil', 'int', 'info', 'biz', 'co', 'in', 'uk'}
        ),
        'suspicious_file_extension': int(
            filename.endswith(('.exe', '.dll', '.bat', '.cmd', '.js', '.vbs', '.ps1', '.apk', '.jar'))
        ),
        'domain_name_length': len(domain_name),
        'percentage_numeric_chars': (
            100 * sum(char.isdigit() for char in url) / len(url) if url else 0
        ),
    }