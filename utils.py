import re
import urllib.parse
import tldextract
import numpy as np

# =====================================================
# ✅ FUNCTION: Extract features from a single URL
# =====================================================
def extract_features(url):
    features = {}

    # 1️⃣ Basic length-based features
    features['url_length'] = len(url)
    features['hostname_length'] = len(urllib.parse.urlparse(url).netloc)
    features['path_length'] = len(urllib.parse.urlparse(url).path)
    
    # 2️⃣ Count of special characters
    features['count_dot'] = url.count('.')
    features['count_hyphen'] = url.count('-')
    features['count_at'] = url.count('@')
    features['count_question'] = url.count('?')
    features['count_equal'] = url.count('=')
    features['count_slash'] = url.count('/')
    features['count_https'] = url.count('https')
    features['count_http'] = url.count('http')

    # 3️⃣ Domain-related features
    ext = tldextract.extract(url)
    features['subdomain_length'] = len(ext.subdomain)
    features['domain_length'] = len(ext.domain)
    features['suffix_length'] = len(ext.suffix)

    # 4️⃣ Presence of suspicious words
    suspicious_words = ['secure', 'account', 'login', 'update', 'free', 'verify', 'bank', 'signin']
    features['contains_suspicious_word'] = int(any(word in url.lower() for word in suspicious_words))

    # 5️⃣ Numeric features
    features['count_digits'] = sum(c.isdigit() for c in url)
    
    # 6️⃣ Use of IP address in URL
    features['contains_ip'] = int(bool(re.search(r'(\d{1,3}\.){3}\d{1,3}', url)))

    # 7️⃣ HTTPS presence
    features['uses_https'] = int(url.startswith('https'))

    # Return as NumPy array (for model input)
    return np.array(list(features.values())).reshape(1, -1)


# =====================================================
# ✅ FUNCTION: Get feature names (for training consistency)
# =====================================================
def get_feature_names():
    return [
        'url_length', 'hostname_length', 'path_length', 'count_dot', 'count_hyphen',
        'count_at', 'count_question', 'count_equal', 'count_slash', 'count_https', 'count_http',
        'subdomain_length', 'domain_length', 'suffix_length',
        'contains_suspicious_word', 'count_digits', 'contains_ip', 'uses_https'
    ]
