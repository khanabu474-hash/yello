# ╔══════════════════════════════════════════════════════════════════════════╗
# ║  LAMLIBAAS BACKEND — Railway Environment Variables                      ║
# ║  Add ALL of these in Railway dashboard → Variables tab                  ║
# ╚══════════════════════════════════════════════════════════════════════════╝

# ── REQUIRED ────────────────────────────────────────────────────────────────
DJANGO_SECRET_KEY=replace-with-50-random-chars-openssl-rand-base64-50
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=your-app.up.railway.app

# ── CORS — Your Netlify frontend URL ────────────────────────────────────────
CORS_ALLOWED_ORIGINS=https://sensational-halva-ae1d27.netlify.app
FRONTEND_URL=https://sensational-halva-ae1d27.netlify.app

# ── DATABASE ─────────────────────────────────────────────────────────────────
# Leave empty to use SQLite (fine for small stores)
# Or: Railway → Add Service → Database → PostgreSQL (auto-sets DATABASE_URL)
DATABASE_URL=

# ── STORE INFO ───────────────────────────────────────────────────────────────
STORE_OWNER_EMAIL=infolamlibaas@gmail.com
ENABLED_PAYMENT_METHODS=jazzcash,easypaisa,bank_transfer,cod

# ── BANK TRANSFER ────────────────────────────────────────────────────────────
BANK_NAME=Meezan Bank
BANK_ACCOUNT_TITLE=Lamlibaas Kids
BANK_ACCOUNT_NUMBER=01234567890123
BANK_IBAN=PK00MEZN0001234567890123

# ── JAZZCASH (sandbox until you get merchant account) ───────────────────────
JAZZCASH_MODE=sandbox
JAZZCASH_MERCHANT_ID=
JAZZCASH_PASSWORD=
JAZZCASH_INTEGRITY_SALT=
JAZZCASH_RETURN_URL=https://sensational-halva-ae1d27.netlify.app/order-tracking.html

# ── EASYPAISA ────────────────────────────────────────────────────────────────
EASYPAISA_MODE=sandbox
EASYPAISA_STORE_ID=
EASYPAISA_HASH_KEY=
EASYPAISA_RETURN_URL=https://sensational-halva-ae1d27.netlify.app/order-tracking.html

# ── EMAIL (optional — prints to log if not set) ──────────────────────────────
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587

# ── CLOUDINARY (optional — for product image uploads) ───────────────────────
# Get from cloudinary.com dashboard → Copy CLOUDINARY_URL
CLOUDINARY_URL=

# ── TWILIO SMS OTP (optional) ───────────────────────────────────────────────
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_FROM_NUMBER=
