from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

# ── Admin branding ──────────────────────────────────────────────────────────
admin.site.site_title  = "Lamlibaas Admin"
admin.site.site_header = "🧵 Lamlibaas Admin"
admin.site.index_title = "Dashboard"



urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("shop.urls")),
    path("api/v1/orders/", include("orders.urls")),
    path("api/v1/auth/", include("accounts.urls")),
    path("api/v1/payments/", include("payments.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
