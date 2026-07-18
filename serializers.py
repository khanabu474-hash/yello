#!/bin/bash
# Run this ONCE in cPanel Terminal after uploading files
# cPanel → Terminal (or SSH)

echo "Installing packages..."
pip install -r requirements.txt

echo "Running migrations..."
python manage.py migrate --noinput

echo "Collecting static files..."
mkdir -p staticfiles
python manage.py collectstatic --noinput --clear

echo "Seeding real products..."
python manage.py seed_demo

echo ""
echo "✅ Setup complete!"
echo "Now create superuser for /admin access:"
echo "python manage.py createsuperuser"
