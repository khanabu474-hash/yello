# Lamlibaas — cPanel Deployment Guide
# Works on Hostinger, GoDaddy, Namecheap, and any cPanel host

## What goes where

```
lamlibaas.com          ← Frontend (public_html folder)
api.lamlibaas.com      ← Backend Django API (separate Python app)
```

---

## PART 1 — Upload the Frontend

1. Login to cPanel → **File Manager**
2. Open the `public_html` folder
3. Upload all files from **lamlibaas-frontend.zip** directly into `public_html`
   (not inside a subfolder — index.html should be at `public_html/index.html`)
4. Your website is now live at `https://lamlibaas.com`

---

## PART 2 — Set up the Django Backend (API)

### Step 1 — Create a subdomain
cPanel → **Subdomains** → create `api.lamlibaas.com`
- Document Root: `/home/yourusername/lamlibaas-api`

### Step 2 — Set up Python App
cPanel → **Setup Python App** (under Software section)
- Click **Create Application**
- Python version: **3.12** (or highest available)
- Application root: `lamlibaas-api`
- Application URL: `api.lamlibaas.com`
- Application startup file: `passenger_wsgi.py`
- Application Entry point: `application`
- Click **Create**

### Step 3 — Upload backend files
- Go to File Manager → `lamlibaas-api` folder
- Upload all files from **lamlibaas-backend-cpanel.zip** into this folder

### Step 4 — Install packages & set up database
In cPanel → **Terminal** (or SSH), run:
```bash
cd ~/lamlibaas-api
source ~/virtualenv/lamlibaas-api/3.12/bin/activate
bash setup.sh
python manage.py createsuperuser
```

### Step 5 — Set Environment Variables
In cPanel → Setup Python App → your app → **Environment variables**, add:

```
DJANGO_SECRET_KEY     = (generate at djecrety.ir — copy & paste)
DJANGO_DEBUG          = False
DJANGO_ALLOWED_HOSTS  = api.lamlibaas.com
CORS_ALLOWED_ORIGINS  = https://lamlibaas.com,https://www.lamlibaas.com
FRONTEND_URL          = https://lamlibaas.com
STORE_OWNER_EMAIL     = infolamlibaas@gmail.com
ENABLED_PAYMENT_METHODS = jazzcash,easypaisa,bank_transfer
BANK_NAME             = (your bank)
BANK_ACCOUNT_TITLE    = (your full name)
BANK_ACCOUNT_NUMBER   = (your account number)
BANK_IBAN             = (your IBAN)
```

### Step 6 — Restart the app
In cPanel → Setup Python App → click **Restart** on your app

### Step 7 — Test it's working
Should show: `{"status": "ok", "service": "lamlibaas-api"}`

---

## PART 3 — Connect Frontend to Backend

Open `public_html/js/api.js` in File Manager → Edit
Find line 17:
```js
const PRODUCTION_API_URL = 'https://last-production-0e2f.up.railway.app/api/v1';
```
Change it to:
```js
const PRODUCTION_API_URL = 'https://api.lamlibaas.com/api/v1';
```
Save. Done — your frontend now talks to your own backend.

---

## Daily admin use

- Add/edit products: `https://api.lamlibaas.com/admin/`
- View orders: `https://api.lamlibaas.com/admin/orders/order/`
- Mark bank transfers paid: find the order → change payment_status to "paid"
- Add coupons: `https://api.lamlibaas.com/admin/shop/coupon/`

---

## If your host does NOT support Python apps

Some basic shared hosting plans (cheap GoDaddy economy plans) don't support
Python. In that case:
- Frontend still uploads to public_html exactly the same way
- For the backend, use Railway free tier (we already have it configured)
  or upgrade to a VPS plan on your host

Check: cPanel → Software — if you see "Setup Python App", you're good.
