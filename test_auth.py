from django.contrib import admin
from django.utils.html import format_html
from .models import PaymentAttempt


GATEWAY_COLOURS = {
    "jazzcash":      ("#1a237e", "#e8eaf6"),
    "easypaisa":     ("#1b5e20", "#e8f5e9"),
    "bank_transfer": ("#b71c1c", "#ffebee"),
    "cod":           ("#4e342e", "#efebe9"),
}


@admin.register(PaymentAttempt)
class PaymentAttemptAdmin(admin.ModelAdmin):
    list_display = (
        "order_link", "gateway_badge", "amount_display",
        "verified_badge", "created_at",
    )
    readonly_fields = (
        "order", "gateway", "request_payload",
        "callback_payload", "is_verified", "created_at",
    )
    list_filter = ("gateway", "is_verified", "created_at")
    search_fields = ("order__order_number",)
    ordering = ("-created_at",)

    def order_link(self, obj):
        from django.urls import reverse
        url = reverse("admin:orders_order_change", args=[obj.order.pk])
        return format_html(
            '<a href="{}" style="font-weight:700;color:#512da8">{}</a>',
            url, obj.order.order_number,
        )
    order_link.short_description = "Order"

    def gateway_badge(self, obj):
        fg, bg = GATEWAY_COLOURS.get(obj.gateway, ("#333", "#eee"))
        return format_html(
            '<span style="background:{};color:{};padding:3px 10px;border-radius:20px;'
            'font-size:.78rem;font-weight:700">{}</span>',
            bg, fg, obj.gateway.replace("_", " ").title(),
        )
    gateway_badge.short_description = "Gateway"

    def amount_display(self, obj):
        return format_html(
            '<strong style="color:#2e7d32">Rs {:,.0f}</strong>', obj.order.total
        )
    amount_display.short_description = "Amount"

    def verified_badge(self, obj):
        if obj.is_verified:
            return format_html(
                '<span style="background:#e8f5e9;color:#2e7d32;padding:2px 10px;'
                'border-radius:20px;font-weight:700;font-size:.8rem">✓ Verified</span>'
            )
        return format_html(
            '<span style="background:#fff3e0;color:#e65100;padding:2px 10px;'
            'border-radius:20px;font-weight:700;font-size:.8rem">Pending</span>'
        )
    verified_badge.short_description = "Verified?"
