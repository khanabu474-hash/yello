from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from .models import Order, OrderItem


# ── colour map for order status badges ──────────────────────────────────────
STATUS_COLOURS = {
    "pending":   ("#ff9800", "#fff3e0"),   # orange
    "confirmed": ("#1976d2", "#e3f2fd"),   # blue
    "packed":    ("#7b1fa2", "#f3e5f5"),   # purple
    "shipped":   ("#0288d1", "#e1f5fe"),   # teal
    "delivered": ("#388e3c", "#e8f5e9"),   # green
    "cancelled": ("#d32f2f", "#ffebee"),   # red
    "returned":  ("#5d4037", "#efebe9"),   # brown
}
PAYMENT_COLOURS = {
    "unpaid":         ("#9e9e9e", "#f5f5f5"),
    "pending_review": ("#ff9800", "#fff3e0"),
    "paid":           ("#388e3c", "#e8f5e9"),
    "refunded":       ("#1976d2", "#e3f2fd"),
    "failed":         ("#d32f2f", "#ffebee"),
}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "size", "quantity", "unit_price", "line_total")
    fields = ("product", "size", "quantity", "unit_price", "line_total")
    can_delete = False

    def line_total(self, obj):
        return format_html("<strong>Rs {}</strong>", obj.quantity * obj.unit_price)
    line_total.short_description = "Line Total"


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "order_number", "customer_display", "city_display",
        "status_badge", "payment_method_display", "payment_badge",
        "total_display", "created_display",
    )
    list_filter = ("status", "payment_method", "payment_status", "created_at")
    search_fields = (
        "order_number", "shipping_full_name",
        "shipping_phone", "guest_email", "shipping_city",
    )
    readonly_fields = (
        "order_number", "subtotal", "shipping_fee",
        "discount_amount", "total", "created_at", "updated_at",
        "gateway_txn_ref",
    )
    inlines = [OrderItemInline]
    date_hierarchy = "created_at"
    list_per_page = 30
    save_on_top = True

    fieldsets = (
        ("🆔 Order", {
            "fields": ("order_number", "user", "status"),
        }),
        ("💳 Payment", {
            "fields": ("payment_method", "payment_status", "gateway_txn_ref", "payment_proof"),
        }),
        ("🏠 Delivery Address", {
            "fields": (
                "shipping_full_name", "shipping_phone",
                "shipping_street", "shipping_city",
                "shipping_province", "shipping_postal_code",
            ),
        }),
        ("👤 Guest Info", {
            "classes": ("collapse",),
            "fields": ("guest_name", "guest_email", "guest_phone"),
        }),
        ("💰 Totals", {
            "fields": ("subtotal", "shipping_fee", "discount_amount", "total", "coupon"),
        }),
        ("📝 Notes", {
            "classes": ("collapse",),
            "fields": ("notes",),
        }),
        ("🕐 Timestamps", {
            "classes": ("collapse",),
            "fields": ("created_at", "updated_at"),
        }),
    )

    # ── bulk actions ────────────────────────────────────────────────────────
    actions = [
        "mark_confirmed", "mark_packed", "mark_shipped",
        "mark_delivered", "mark_cancelled",
    ]

    @admin.action(description="✅ Mark selected orders as Confirmed")
    def mark_confirmed(self, request, qs):
        n = qs.update(status="confirmed")
        self.message_user(request, f"{n} order(s) marked as Confirmed.")

    @admin.action(description="📦 Mark selected orders as Packed")
    def mark_packed(self, request, qs):
        n = qs.update(status="packed")
        self.message_user(request, f"{n} order(s) marked as Packed.")

    @admin.action(description="🚚 Mark selected orders as Shipped")
    def mark_shipped(self, request, qs):
        n = qs.update(status="shipped")
        self.message_user(request, f"{n} order(s) marked as Shipped.")

    @admin.action(description="🏁 Mark selected orders as Delivered")
    def mark_delivered(self, request, qs):
        n = qs.update(status="delivered")
        self.message_user(request, f"{n} order(s) marked as Delivered.")

    @admin.action(description="❌ Cancel selected orders")
    def mark_cancelled(self, request, qs):
        n = qs.update(status="cancelled")
        self.message_user(request, f"{n} order(s) cancelled.")

    # ── display helpers ─────────────────────────────────────────────────────
    def customer_display(self, obj):
        name = obj.shipping_full_name or obj.guest_name or "—"
        phone = obj.shipping_phone or obj.guest_phone or ""
        return format_html(
            '<strong>{}</strong><br><small style="color:#888">{}</small>', name, phone
        )
    customer_display.short_description = "Customer"

    def city_display(self, obj):
        return format_html(
            '<span style="font-size:.8rem">📍 {}</span>', obj.shipping_city or "—"
        )
    city_display.short_description = "City"

    def status_badge(self, obj):
        fg, bg = STATUS_COLOURS.get(obj.status, ("#333", "#eee"))
        label = obj.get_status_display()
        return format_html(
            '<span style="background:{};color:{};padding:3px 10px;border-radius:30px;'
            'font-size:.75rem;font-weight:700;white-space:nowrap">{}</span>',
            bg, fg, label,
        )
    status_badge.short_description = "Status"
    status_badge.admin_order_field = "status"

    def payment_badge(self, obj):
        fg, bg = PAYMENT_COLOURS.get(obj.payment_status, ("#333", "#eee"))
        label = obj.get_payment_status_display()
        return format_html(
            '<span style="background:{};color:{};padding:3px 10px;border-radius:30px;'
            'font-size:.75rem;font-weight:700;white-space:nowrap">{}</span>',
            bg, fg, label,
        )
    payment_badge.short_description = "Paid?"
    payment_badge.admin_order_field = "payment_status"

    def payment_method_display(self, obj):
        icons = {
            "jazzcash": "📱", "easypaisa": "📲",
            "bank_transfer": "🏦", "cod": "💵",
        }
        icon = icons.get(obj.payment_method, "💳")
        return format_html("{} {}", icon, obj.get_payment_method_display())
    payment_method_display.short_description = "Method"

    def total_display(self, obj):
        return format_html(
            '<strong style="color:#2e7d32;font-size:1rem">Rs&nbsp;{:,.0f}</strong>',
            obj.total,
        )
    total_display.short_description = "Total"
    total_display.admin_order_field = "total"

    def created_display(self, obj):
        return format_html(
            '<span style="font-size:.8rem;color:#666">{}</span>',
            timezone.localtime(obj.created_at).strftime("%d %b %Y<br>%I:%M %p"),
        )
    created_display.short_description = "Placed At"
    created_display.admin_order_field = "created_at"

    def changelist_view(self, request, extra_context=None):
        """Inject KPI summary cards into the order list page."""
        now = timezone.now()
        today = now.date()
        week_ago = now - timedelta(days=7)

        qs = Order.objects.all()

        extra_context = extra_context or {}
        extra_context["kpis"] = {
            "today_orders": qs.filter(created_at__date=today).count(),
            "today_revenue": qs.filter(created_at__date=today).aggregate(
                t=Sum("total"))["t"] or 0,
            "pending": qs.filter(status="pending").count(),
            "week_revenue": qs.filter(created_at__gte=week_ago).aggregate(
                t=Sum("total"))["t"] or 0,
            "pending_review": qs.filter(payment_status="pending_review").count(),
            "total_orders": qs.count(),
        }
        return super().changelist_view(request, extra_context=extra_context)
