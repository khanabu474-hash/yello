from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Sum, Count, Avg
from .models import Category, Product, ProductSize, Coupon, Wishlist, ContactMessage


class ProductSizeInline(admin.TabularInline):
    model = ProductSize
    extra = 2
    fields = ("size_label", "stock_quantity", "stock_badge")
    readonly_fields = ("stock_badge",)

    def stock_badge(self, obj):
        if obj.pk is None:
            return "—"
        if obj.stock_quantity == 0:
            return format_html(
                '<span style="color:#d32f2f;font-weight:700">⚠ OUT OF STOCK</span>'
            )
        if obj.stock_quantity <= 5:
            return format_html(
                '<span style="color:#f57c00;font-weight:700">⚡ Low ({} left)</span>',
                obj.stock_quantity,
            )
        return format_html(
            '<span style="color:#388e3c;font-weight:700">✓ In stock</span>'
        )
    stock_badge.short_description = "Stock status"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "parent", "product_count")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)

    def product_count(self, obj):
        n = obj.products.filter(is_active=True).count()
        return format_html(
            '<span style="background:#e8f5e9;color:#388e3c;padding:2px 10px;'
            'border-radius:20px;font-weight:700">{} products</span>', n
        )
    product_count.short_description = "Active Products"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "image_preview", "name", "category_badge", "gender_badge",
        "price_display", "stock_display", "status_flags", "created_at",
    )
    list_filter = ("category", "gender", "is_active", "is_featured")
    search_fields = ("name", "sku", "description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductSizeInline]
    list_per_page = 25
    save_on_top = True
    actions = ["make_active", "make_inactive", "make_featured", "remove_featured"]

    fieldsets = (
        ("📋 Basic Info", {
            "fields": ("name", "slug", "category", "gender", "age_min", "age_max", "description"),
        }),
        ("💰 Pricing & Stock", {
            "fields": ("price", "compare_at_price", "sku", "stock_quantity", "is_active", "is_featured"),
            "description": "Set compare_at_price higher than price to show a sale badge and strikethrough.",
        }),
        ("📸 Photos", {
            "fields": ("primary_image", "secondary_image", "primary_image_url", "secondary_image_url"),
            "description": "Upload real product photos here. URL fields are a quick fallback for demos.",
        }),
        ("⭐ Ratings (auto-updated)", {
            "classes": ("collapse",),
            "fields": ("rating_avg", "rating_count"),
        }),
    )

    # ── bulk actions ─────────────────────────────────────────────────────────
    @admin.action(description="✅ Activate selected products")
    def make_active(self, request, qs):
        n = qs.update(is_active=True)
        self.message_user(request, f"{n} product(s) activated.")

    @admin.action(description="🚫 Deactivate selected products")
    def make_inactive(self, request, qs):
        n = qs.update(is_active=False)
        self.message_user(request, f"{n} product(s) deactivated.")

    @admin.action(description="⭐ Mark as Featured")
    def make_featured(self, request, qs):
        n = qs.update(is_featured=True)
        self.message_user(request, f"{n} product(s) marked as featured.")

    @admin.action(description="☆ Remove Featured flag")
    def remove_featured(self, request, qs):
        n = qs.update(is_featured=False)
        self.message_user(request, f"{n} product(s) removed from featured.")

    # ── display helpers ───────────────────────────────────────────────────────
    def image_preview(self, obj):
        url = None
        if obj.primary_image:
            url = obj.primary_image.url
        elif obj.primary_image_url:
            url = obj.primary_image_url
        if url:
            return format_html(
                '<img src="{}" style="height:52px;width:52px;object-fit:cover;'
                'border-radius:8px;border:2px solid #eee;">', url
            )
        return format_html(
            '<div style="height:52px;width:52px;background:#f0e6ff;border-radius:8px;'
            'display:flex;align-items:center;justify-content:center;font-size:1.4rem">👗</div>'
        )
    image_preview.short_description = ""

    def category_badge(self, obj):
        if not obj.category:
            return "—"
        return format_html(
            '<span style="background:#ede7f6;color:#512da8;padding:2px 9px;'
            'border-radius:20px;font-size:.78rem;font-weight:700">{}</span>',
            obj.category.name,
        )
    category_badge.short_description = "Category"
    category_badge.admin_order_field = "category"

    def gender_badge(self, obj):
        colours = {
            "girls": ("#e91e63", "#fce4ec"),
            "boys": ("#1565c0", "#e3f2fd"),
            "unisex": ("#546e7a", "#eceff1"),
        }
        fg, bg = colours.get(obj.gender, ("#333", "#eee"))
        return format_html(
            '<span style="background:{};color:{};padding:2px 9px;border-radius:20px;'
            'font-size:.78rem;font-weight:700">{}</span>',
            bg, fg, obj.get_gender_display(),
        )
    gender_badge.short_description = "Gender"

    def price_display(self, obj):
        if obj.compare_at_price and obj.compare_at_price > obj.price:
            return format_html(
                '<strong style="color:#2e7d32">Rs {:,.0f}</strong>'
                '<br><small style="text-decoration:line-through;color:#999">Rs {:,.0f}</small>',
                obj.price, obj.compare_at_price,
            )
        return format_html('<strong>Rs {:,.0f}</strong>', obj.price)
    price_display.short_description = "Price"
    price_display.admin_order_field = "price"

    def stock_display(self, obj):
        qty = obj.stock_quantity
        if qty == 0:
            return format_html(
                '<span style="color:#d32f2f;font-weight:700">⚠ Out of stock</span>'
            )
        if qty <= 10:
            return format_html(
                '<span style="color:#f57c00;font-weight:700">⚡ {}</span>', qty
            )
        return format_html(
            '<span style="color:#388e3c;font-weight:700">✓ {}</span>', qty
        )
    stock_display.short_description = "Stock"
    stock_display.admin_order_field = "stock_quantity"

    def status_flags(self, obj):
        flags = []
        if obj.is_active:
            flags.append('<span style="color:#388e3c;font-size:.8rem">● Live</span>')
        else:
            flags.append('<span style="color:#d32f2f;font-size:.8rem">● Hidden</span>')
        if obj.is_featured:
            flags.append('<span style="color:#f9a825;font-size:.8rem">⭐ Featured</span>')
        if obj.is_on_sale:
            flags.append('<span style="color:#e91e63;font-size:.8rem">🔖 Sale</span>')
        return format_html("<br>".join(flags))
    status_flags.short_description = "Flags"


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = (
        "code_display", "discount_display", "min_subtotal",
        "usage_display", "active_badge", "expires_at",
    )
    list_filter = ("is_active", "discount_type")
    search_fields = ("code",)

    def code_display(self, obj):
        return format_html(
            '<code style="background:#f3e5f5;color:#7b1fa2;padding:3px 10px;'
            'border-radius:6px;font-size:.95rem;font-weight:700">{}</code>',
            obj.code,
        )
    code_display.short_description = "Code"

    def discount_display(self, obj):
        if obj.discount_type == "percent":
            return format_html('<strong>{}% off</strong>', obj.discount_value)
        return format_html('<strong>Rs {:,.0f} off</strong>', obj.discount_value)
    discount_display.short_description = "Discount"

    def usage_display(self, obj):
        from orders.models import Order
        uses = Order.objects.filter(coupon=obj).count()
        return format_html(
            '<span style="color:#1565c0;font-weight:700">{} orders</span>', uses
        )
    usage_display.short_description = "Used"

    def active_badge(self, obj):
        if obj.is_active:
            return format_html(
                '<span style="background:#e8f5e9;color:#2e7d32;padding:2px 10px;'
                'border-radius:20px;font-weight:700;font-size:.8rem">✓ Active</span>'
            )
        return format_html(
            '<span style="background:#ffebee;color:#c62828;padding:2px 10px;'
            'border-radius:20px;font-weight:700;font-size:.8rem">Inactive</span>'
        )
    active_badge.short_description = "Status"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "message_preview", "created_at", "read_badge")
    readonly_fields = ("name", "email", "message", "created_at")
    list_filter = ("is_read",)
    search_fields = ("name", "email", "message")
    actions = ["mark_read", "mark_unread"]

    def message_preview(self, obj):
        preview = obj.message[:80] + ("…" if len(obj.message) > 80 else "")
        return format_html('<span style="color:#555">{}</span>', preview)
    message_preview.short_description = "Message"

    def read_badge(self, obj):
        if obj.is_read:
            return format_html(
                '<span style="color:#9e9e9e;font-size:.8rem">Read</span>'
            )
        return format_html(
            '<span style="background:#fff3e0;color:#e65100;padding:2px 9px;'
            'border-radius:20px;font-size:.8rem;font-weight:700">● New</span>'
        )
    read_badge.short_description = "Status"

    @admin.action(description="✅ Mark selected messages as read")
    def mark_read(self, request, qs):
        qs.update(is_read=True)

    @admin.action(description="✉ Mark selected messages as unread")
    def mark_unread(self, request, qs):
        qs.update(is_read=False)


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ("user", "product", "created_at")
    search_fields = ("user__email", "product__name")
    raw_id_fields = ("user", "product")
