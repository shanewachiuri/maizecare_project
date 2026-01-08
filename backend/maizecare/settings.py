# Mandatory Security Baseline

# 1. Enforce HTTPS via HSTS
# This tells browsers to only communicate with the server via HTTPS for 1 year
SECURE_HSTS_SECONDS = 31536000 
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# 2. Secure Cookie Handling
# Ensures cookies are only sent over encrypted connections
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# 3. Protocol and Content Protection
# Prevents browsers from guessing the content type (MIME-sniffing)
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = 'DENY' # Prevents Clickjacking

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',   # ✅ ADD THIS
]
