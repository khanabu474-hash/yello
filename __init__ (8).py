import os
from pathlib import Path
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent

# ── Core ──────────────────────────────────────────────────────────────────────
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "change-this-before-going-live")
DEBUG = os.environ.get("DJANGO_DEBUG", "False") == "True"

# Your domains — cPanel sets the main domain and API subdomain
ALLOWED_HOSTS = [
    h.strip()
    for h in os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")
    if h.strip()
]
# Railway/Render/Netlify — always allow these patterns
ALLOWED_HOSTS += [
    ".railway.app",
    ".up.railway.app",
    ".render.com",
    ".netlify.app",
    ".onrender.com",
]

# ── Apps ──────────────────────────────────────────────────────────────────────

# ── Jazzmin admin theme ───────────────────────────────────────────────────────
JAZZMIN_SETTINGS = {
    "site_title": "Lamlibaas Admin",
    "site_header": "🧵 Lamlibaas",
    "site_brand": "Lamlibaas",
    "welcome_sign": "Welcome to Lamlibaas Admin Panel",
    "copyright": "© 2026 Lamlibaas Kids",
    "search_model": ["orders.Order", "shop.Product", "accounts.User"],
    "topmenu_links": [
        {"name": "🏠 Home",       "url": "admin:index"},
        {"name": "📦 Orders",     "url": "admin:orders_order_changelist"},
        {"name": "👗 Products",   "url": "admin:shop_product_changelist"},
        {"name": "👥 Customers",  "url": "admin:accounts_user_changelist"},
        {"name": "🌐 View Store", "url": "/", "new_window": True},
    ],
    "show_sidebar": True,
    "navigation_expanded": True,
    "order_with_respect_to": ["orders","shop","accounts","payments","auth"],
    "icons": {
        "auth": "fas fa-users-cog",
        "accounts.User": "fas fa-user",
        "orders.Order": "fas fa-shopping-bag",
        "shop.Product": "fas fa-tshirt",
        "shop.Coupon": "fas fa-percent",
        "shop.ContactMessage": "fas fa-envelope",
        "payments.PaymentAttempt": "fas fa-credit-card",
    },
    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",
    "related_modal_active": True,
    "changeform_format": "horizontal_tabs",
}
JAZZMIN_UI_TWEAKS = {
    "theme": "darkly",
    "dark_mode_theme": "darkly",
    "navbar": "navbar-dark",
    "sidebar": "sidebar-dark-purple",
    "brand_colour": "navbar-purple",
    "accent": "accent-purple",
    "navbar_fixed": True,
    "sidebar_fixed": True,
    "actions_sticky_top": True,
}

INSTALLED_APPS = [
    "jazzmin",          # must be BEFORE django.contrib.admin
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

if bool(os.environ.get("CLOUDINARY_URL")):
    INSTALLED_APPS += ["cloudinary_storage", "cloudinary"]

INSTALLED_APPS += [
    "rest_framework",
    "rest_framework_simplejwt",
    "corsheaders",
    "accounts",
    "shop",
    "orders",
    "payments",
]

# ── Middleware ─────────────────────────────────────────────────────────────────
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "urls"
WSGI_APPLICATION = "wsgi.application"

TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.debug",
        "django.template.context_processors.request",
        "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]

# ── Database ───────────────────────────────────────────────────────────────────
# cPanel gives you MySQL by default. To use it:
# 1. Create a MySQL database in cPanel → MySQL Databases
# 2. Set these environment variables in cPanel → Python App → Environment variables
# OR use SQLite (works fine for small stores, no extra setup needed)
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
if DATABASE_URL and DATABASE_URL.startswith(("postgres://", "postgresql://", "mysql://")):
    import dj_database_url
    DATABASES = {"default": dj_database_url.parse(DATABASE_URL, conn_max_age=600)}
else:
    # SQLite — simplest, works perfectly for a small kids clothing store
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }}

AUTH_USER_MODEL = "accounts.User"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
]

# ── Localisation ───────────────────────────────────────────────────────────────
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Karachi"
USE_I18N = True
USE_TZ = True

# ── Static & Media ─────────────────────────────────────────────────────────────
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
if bool(os.environ.get("CLOUDINARY_URL")):
    STORAGES["default"] = {"BACKEND": "cloudinary_storage.storage.MediaCloudinaryStorage"}

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ── DRF / JWT ──────────────────────────────────────────────────────────────────
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ("rest_framework_simplejwt.authentication.JWTAuthentication",),
    "DEFAULT_PERMISSION_CLASSES": ("rest_framework.permissions.IsAuthenticated",),
}
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(days=1),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=30),
}

# ── CORS ────────────────────────────────────────────────────────────────────────
# Your main domain (where the frontend lives)
_cors = os.environ.get("CORS_ALLOWED_ORIGINS", "http://localhost:5173")
CORS_ALLOWED_ORIGINS = [o.strip() for o in _cors.split(",") if o.strip()]
# Always allow Netlify preview + Railway internal
CORS_ALLOWED_ORIGIN_REGEXES = [
    r"^https://.*\.netlify\.app$",
    r"^https://.*\.railway\.app$",
    r"^https://.*\.up\.railway\.app$",
    r"^http://localhost:\d+$",
]
CORS_ALLOW_CREDENTIALS = True

# ── Store config ───────────────────────────────────────────────────────────────
FRONTEND_URL = os.environ.get("FRONTEND_URL", "http://localhost:5173")
STORE_OWNER_EMAIL = os.environ.get("STORE_OWNER_EMAIL", "infolamlibaas@gmail.com")

ENABLED_PAYMENT_METHODS = [
    m.strip()
    for m in os.environ.get("ENABLED_PAYMENT_METHODS", "jazzcash,easypaisa,bank_transfer").split(",")
    if m.strip()
]

BANK_TRANSFER_DETAILS = {
    "bank_name": os.environ.get("BANK_NAME", ""),
    "account_title": os.environ.get("BANK_ACCOUNT_TITLE", ""),
    "account_number": os.environ.get("BANK_ACCOUNT_NUMBER", ""),
    "iban": os.environ.get("BANK_IBAN", ""),
}

# ── JazzCash ───────────────────────────────────────────────────────────────────
JAZZCASH_MODE = os.environ.get("JAZZCASH_MODE", "sandbox")
JAZZCASH_MERCHANT_ID = os.environ.get("JAZZCASH_MERCHANT_ID", "")
JAZZCASH_PASSWORD = os.environ.get("JAZZCASH_PASSWORD", "")
JAZZCASH_INTEGRITY_SALT = os.environ.get("JAZZCASH_INTEGRITY_SALT", "")
JAZZCASH_RETURN_URL = os.environ.get("JAZZCASH_RETURN_URL", f"{FRONTEND_URL}/order-tracking.html")

# ── EasyPaisa ──────────────────────────────────────────────────────────────────
EASYPAISA_MODE = os.environ.get("EASYPAISA_MODE", "sandbox")
EASYPAISA_STORE_ID = os.environ.get("EASYPAISA_STORE_ID", "")
EASYPAISA_HASH_KEY = os.environ.get("EASYPAISA_HASH_KEY", "")
EASYPAISA_RETURN_URL = os.environ.get("EASYPAISA_RETURN_URL", f"{FRONTEND_URL}/order-tracking.html")

# ── Email ──────────────────────────────────────────────────────────────────────
EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "")
if EMAIL_HOST_USER:
    EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
    EMAIL_HOST = os.environ.get("EMAIL_HOST", "smtp.gmail.com")
    EMAIL_PORT = int(os.environ.get("EMAIL_PORT", "587"))
    EMAIL_USE_TLS = True
    EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "")
    DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
else:
    EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
    DEFAULT_FROM_EMAIL = "infolamlibaas@gmail.com"

# ── SMS (Twilio OTP) ───────────────────────────────────────────────────────────
TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "")
TWILIO_FROM_NUMBER = os.environ.get("TWILIO_FROM_NUMBER", "")


# Railway HTTPS proxy
CSRF_TRUSTED_ORIGINS = [
    "https://*.railway.app",
    "https://*.up.railway.app",
    "https://*.netlify.app",
]
if os.environ.get("FRONTEND_URL"):
    CSRF_TRUSTED_ORIGINS.append(os.environ["FRONTEND_URL"])

# ── HTTPS in production ────────────────────────────────────────────────────────
if not DEBUG and os.environ.get("DJANGO_ALLOWED_HOSTS"):
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
