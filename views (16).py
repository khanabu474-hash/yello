from django.core.management.base import BaseCommand
from shop.models import Category, Product, ProductSize, Coupon


REAL_PRODUCTS = [
    dict(
        name="Pink Cow Print Co-ord Set",
        cat="Stitched", gender="girls", age=(3, 12),
        price=2499, was=3499, rating=4.9, reviews=34, featured=False,
        img="https://reddo-a9aa28.netlify.app/assets/products/pink-cow-print-1.jpg",
        img2="https://reddo-a9aa28.netlify.app/assets/products/pink-cow-print-2.jpg",
        desc="Playful pink & white cow-print co-ord set in soft breathable cotton. Features a round-neck kurta with lace trim detailing at hem and sleeves, paired with matching shalwar. Perfect for casual outings and everyday wear.",
        sizes=["26","28","30","32","34","36"],
    ),
    dict(
        name="Yellow Leopard Print Frock with Trouser",
        cat="Stitched", gender="girls", age=(3, 12),
        price=2799, was=3799, rating=5.0, reviews=41, featured=True,
        img="https://reddo-a9aa28.netlify.app/assets/products/yellow-leopard-1.jpg",
        img2="https://reddo-a9aa28.netlify.app/assets/products/yellow-leopard-2.jpg",
        desc="Bold yellow leopard-print A-line frock with black ruffle flutter sleeves and gold button-down placket. Comes with matching printed trousers and lace trim at hem. A head-turning statement outfit for parties and celebrations.",
        sizes=["26","28","30","32","34","36"],
    ),
    dict(
        name="Red Tile Print Kurta Shalwar",
        cat="Stitched", gender="girls", age=(3, 12),
        price=2299, was=None, rating=4.8, reviews=27, featured=True,
        img="https://reddo-a9aa28.netlify.app/assets/products/red-tile-print.jpg",
        img2="https://reddo-a9aa28.netlify.app/assets/products/red-tile-print.jpg",
        desc="Elegant cream & red tile-motif kurta with a beautiful flared cut and keyhole neckline. Paired with matching slim-leg trousers. Crafted in soft printed lawn — ideal for family events and Eid gatherings.",
        sizes=["26","28","30","32","34","36"],
    ),
    dict(
        name="Purple Zebra Print Co-ord Set",
        cat="Stitched", gender="girls", age=(3, 12),
        price=2599, was=3299, rating=4.7, reviews=19, featured=False,
        img="https://reddo-a9aa28.netlify.app/assets/products/purple-zebra.jpg",
        img2="https://reddo-a9aa28.netlify.app/assets/products/purple-zebra.jpg",
        desc="Striking purple & gold zebra-stripe co-ord set with V-neckline and gold pom-pom trim at hem and cuffs. Soft lawn fabric with a relaxed silhouette — comfortable enough for all-day wear with a stylish edge.",
        sizes=["26","28","30","32","34","36"],
    ),
    dict(
        name="Navy Grid Print Kurta Set",
        cat="Stitched", gender="girls", age=(3, 12),
        price=2399, was=None, rating=4.8, reviews=22, featured=True,
        img="https://reddo-a9aa28.netlify.app/assets/products/navy-grid-1.jpg",
        img2="https://reddo-a9aa28.netlify.app/assets/products/navy-grid-2.jpg",
        desc="Sophisticated navy & cream grid-stripe kurta with a classic V-neckline and subtle lace trim at cuffs. Paired with wide-leg matching trousers. A versatile outfit that works equally well for school events and casual celebrations.",
        sizes=["26","28","30","32","34","36"],
    ),
]


class Command(BaseCommand):
    help = "Seeds the database with Lamlibaas real products. Safe to re-run — skips existing."

    def handle(self, *args, **options):
        stitched, _ = Category.objects.get_or_create(name="Stitched")

        created = 0
        for p in REAL_PRODUCTS:
            if Product.objects.filter(name=p["name"]).exists():
                self.stdout.write(f"  Skipping (exists): {p['name']}")
                continue
            product = Product.objects.create(
                name=p["name"],
                category=stitched,
                gender=p["gender"],
                age_min=p["age"][0],
                age_max=p["age"][1],
                price=p["price"],
                compare_at_price=p["was"],
                rating_avg=p["rating"],
                rating_count=p["reviews"],
                is_featured=p["featured"],
                is_active=True,
                stock_quantity=50,
                primary_image_url=p["img"],
                secondary_image_url=p["img2"],
                description=p["desc"],
            )
            SIZE_PRICES = {"26":2199,"28":2199,"30":2199,"32":2399,"34":2399,"36":2399}
            for size_label in p["sizes"]:
                ProductSize.objects.create(
                    product=product,
                    size_label=size_label,
                    stock_quantity=10
                )
            created += 1
            self.stdout.write(f"  Created: {p['name']}")

        if not Coupon.objects.filter(code="WELCOME10").exists():
            Coupon.objects.create(code="WELCOME10", discount_type="percent", discount_value=10, min_subtotal=2000)
            self.stdout.write("  Coupon WELCOME10 created")
        if not Coupon.objects.filter(code="SAVE200").exists():
            Coupon.objects.create(code="SAVE200", discount_type="fixed", discount_value=200, min_subtotal=1500)
            self.stdout.write("  Coupon SAVE200 created")

        self.stdout.write(self.style.SUCCESS(f"\n✅ Done — {created} products created, coupons ready."))
