# ============================================================
# Management Command: Seed Sample Data
# Creates categories, brands, and sample perfume products
# ============================================================

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from products.models import Category, Brand, Product, Coupon


class Command(BaseCommand):
    help = 'Seed the database with sample perfume data'

    def handle(self, *args, **kwargs):
        self.stdout.write('🌸 Seeding database with luxury perfume data...\n')

        # ---- Categories ----
        categories_data = [
            {'name': 'Eau de Parfum', 'slug': 'eau-de-parfum', 'description': 'Long-lasting concentrated fragrance'},
            {'name': 'Eau de Toilette', 'slug': 'eau-de-toilette', 'description': 'Light and refreshing daily wear'},
            {'name': 'Cologne', 'slug': 'cologne', 'description': 'Fresh and invigorating scents'},
            {'name': 'Body Mist', 'slug': 'body-mist', 'description': 'Gentle all-over fragrance'},
            {'name': 'Gift Sets', 'slug': 'gift-sets', 'description': 'Curated luxury gift collections'},
            {'name': 'Niche Collection', 'slug': 'niche-collection', 'description': 'Exclusive artisan fragrances'},
        ]
        categories = {}
        for cat_data in categories_data:
            cat, _ = Category.objects.get_or_create(slug=cat_data['slug'], defaults=cat_data)
            categories[cat.slug] = cat

        self.stdout.write(self.style.SUCCESS(f'  ✅ Created {len(categories)} categories'))

        # ---- Brands ----
        brands_data = [
            {'name': 'Maison LUXE', 'slug': 'maison-luxe', 'description': 'French luxury house since 1921'},
            {'name': 'NOIR Paris', 'slug': 'noir-paris', 'description': 'Dark elegance redefined'},
            {'name': 'Velvet & Rose', 'slug': 'velvet-rose', 'description': 'Romance in every drop'},
            {'name': 'Oud Royal', 'slug': 'oud-royal', 'description': 'The finest Arabian oud'},
            {'name': 'Azzura', 'slug': 'azzura', 'description': 'Italian Mediterranean freshness'},
            {'name': 'Étoile', 'slug': 'etoile', 'description': 'Stars of perfumery'},
            {'name': 'Saffron & Silk', 'slug': 'saffron-silk', 'description': 'Exotic oriental luxury'},
            {'name': 'Cascade', 'slug': 'cascade', 'description': 'Nature-inspired clean scents'},
        ]
        brands = {}
        for brand_data in brands_data:
            brand, _ = Brand.objects.get_or_create(slug=brand_data['slug'], defaults=brand_data)
            brands[brand.slug] = brand

        self.stdout.write(self.style.SUCCESS(f'  ✅ Created {len(brands)} brands'))

        # ---- Products ----
        products_data = [
            {
                'name': 'Midnight Noir Intense',
                'slug': 'midnight-noir-intense',
                'brand': brands['noir-paris'],
                'category': categories['eau-de-parfum'],
                'description': 'An intoxicating blend of dark amber, black orchid, and smoky vetiver. Midnight Noir Intense is the embodiment of mysterious elegance — a fragrance for those who dare to stand apart. The deep, velvety layers unfold through the night, leaving an unforgettable trail of sophistication.',
                'short_description': 'Dark amber, black orchid & smoky vetiver — mysterious elegance.',
                'price': 285.00,
                'discount_price': 245.00,
                'size': '100ml',
                'gender': 'U',
                'fragrance_type': 'oriental',
                'top_notes': 'Black Pepper, Bergamot, Pink Pepper',
                'heart_notes': 'Black Orchid, Dark Rose, Jasmine',
                'base_notes': 'Smoky Vetiver, Amber, Musk, Sandalwood',
                'stock': 25,
                'is_featured': True,
                'is_bestseller': True,
                'badge': 'bestseller',
            },
            {
                'name': 'Rose Velvet Dream',
                'slug': 'rose-velvet-dream',
                'brand': brands['velvet-rose'],
                'category': categories['eau-de-parfum'],
                'description': 'A luxurious bouquet of Bulgarian rose, peony, and white musk. Rose Velvet Dream captures the essence of a moonlit garden in full bloom. Each spray reveals layers of romantic florals wrapped in creamy sandalwood warmth.',
                'short_description': 'Bulgarian rose, peony & white musk — romantic luxury.',
                'price': 320.00,
                'size': '75ml',
                'gender': 'W',
                'fragrance_type': 'floral',
                'top_notes': 'Rose Petals, Peony, Lychee',
                'heart_notes': 'Bulgarian Rose, Magnolia, Raspberry',
                'base_notes': 'White Musk, Sandalwood, Vanilla',
                'stock': 18,
                'is_featured': True,
                'badge': 'new',
            },
            {
                'name': 'Oud Royale Supreme',
                'slug': 'oud-royale-supreme',
                'brand': brands['oud-royal'],
                'category': categories['niche-collection'],
                'description': 'The king of fragrances. Rare Cambodian oud paired with golden saffron and aged leather creates an opulent scent fit for royalty. This masterpiece unfolds over hours, revealing deeper layers of precious woods and amber resin.',
                'short_description': 'Rare Cambodian oud, golden saffron & aged leather.',
                'price': 450.00,
                'discount_price': 395.00,
                'size': '100ml',
                'gender': 'M',
                'fragrance_type': 'woody',
                'top_notes': 'Saffron, Cinnamon, Cardamom',
                'heart_notes': 'Cambodian Oud, Aged Leather, Rose Absolute',
                'base_notes': 'Amber Resin, Sandalwood, Musk',
                'stock': 12,
                'is_featured': True,
                'is_bestseller': True,
                'badge': 'limited',
            },
            {
                'name': 'Mediterranean Blue',
                'slug': 'mediterranean-blue',
                'brand': brands['azzura'],
                'category': categories['eau-de-toilette'],
                'description': 'Fresh ocean breeze meets Italian lemon groves. Mediterranean Blue captures the spirit of the Amalfi Coast at sunrise — sparkling citrus notes dance over aquatic accords and sun-warmed driftwood. The perfect summer companion.',
                'short_description': 'Italian lemon, ocean breeze & sun-warmed driftwood.',
                'price': 175.00,
                'size': '100ml',
                'gender': 'M',
                'fragrance_type': 'citrus',
                'top_notes': 'Sicilian Lemon, Bergamot, Sea Salt',
                'heart_notes': 'Ocean Accord, Jasmine, Rosemary',
                'base_notes': 'Driftwood, White Musk, Ambroxan',
                'stock': 35,
                'is_featured': True,
                'badge': 'bestseller',
            },
            {
                'name': 'Étoile D\'Or',
                'slug': 'etoile-dor',
                'brand': brands['etoile'],
                'category': categories['eau-de-parfum'],
                'description': 'Golden warmth in a bottle. Étoile D\'Or blends honeyed amber with Tahitian vanilla and golden iris, creating a luminous fragrance that glows on skin like liquid gold. An evening masterpiece for the connoisseur.',
                'short_description': 'Honeyed amber, Tahitian vanilla & golden iris.',
                'price': 350.00,
                'discount_price': 299.00,
                'size': '50ml',
                'gender': 'W',
                'fragrance_type': 'oriental',
                'top_notes': 'Honey, Mandarin, Saffron',
                'heart_notes': 'Golden Iris, Jasmine Sambac, Osmanthus',
                'base_notes': 'Tahitian Vanilla, Amber, Benzoin',
                'stock': 20,
                'is_featured': True,
                'is_bestseller': True,
                'badge': 'sale',
            },
            {
                'name': 'Saffron Silk Elixir',
                'slug': 'saffron-silk-elixir',
                'brand': brands['saffron-silk'],
                'category': categories['niche-collection'],
                'description': 'An exotic journey through the spice markets of the East. Precious saffron threads intertwine with silky rose and warm cedarwood, creating a fragrance of unparalleled richness. Each application is a ritual of luxury.',
                'short_description': 'Precious saffron, silky rose & warm cedarwood.',
                'price': 395.00,
                'size': '75ml',
                'gender': 'U',
                'fragrance_type': 'spicy',
                'top_notes': 'Saffron, Pink Pepper, Nutmeg',
                'heart_notes': 'Turkish Rose, Oud, Incense',
                'base_notes': 'Cedarwood, Amber, Vanilla, Musk',
                'stock': 15,
                'is_featured': True,
                'badge': 'new',
            },
            {
                'name': 'Cascade Fresh',
                'slug': 'cascade-fresh',
                'brand': brands['cascade'],
                'category': categories['eau-de-toilette'],
                'description': 'Pure nature bottled. Cascade Fresh combines crisp green apple, dewy lily of the valley, and transparent white cedar for a clean, invigorating scent. Like a waterfall in a pristine forest — refreshing and alive.',
                'short_description': 'Green apple, lily of the valley & white cedar.',
                'price': 145.00,
                'size': '100ml',
                'gender': 'U',
                'fragrance_type': 'fresh',
                'top_notes': 'Green Apple, Mint, Bergamot',
                'heart_notes': 'Lily of the Valley, Cucumber, Green Tea',
                'base_notes': 'White Cedar, Musk, Vetiver',
                'stock': 40,
                'badge': 'new',
            },
            {
                'name': 'Maison LUXE No.5',
                'slug': 'maison-luxe-no5',
                'brand': brands['maison-luxe'],
                'category': categories['eau-de-parfum'],
                'description': 'The iconic signature scent. A timeless composition of May rose, ylang-ylang, and powdery iris with a warm amber base. Maison LUXE No.5 is the definition of French elegance — effortless, refined, unforgettable.',
                'short_description': 'May rose, ylang-ylang & powdery iris — French elegance.',
                'price': 380.00,
                'size': '100ml',
                'gender': 'W',
                'fragrance_type': 'floral',
                'top_notes': 'Aldehydes, Neroli, Ylang-Ylang',
                'heart_notes': 'May Rose, Jasmine, Iris',
                'base_notes': 'Amber, Patchouli, Vanilla, Sandalwood',
                'stock': 22,
                'is_bestseller': True,
                'badge': 'bestseller',
            },
            {
                'name': 'NOIR Leather & Smoke',
                'slug': 'noir-leather-smoke',
                'brand': brands['noir-paris'],
                'category': categories['cologne'],
                'description': 'Raw, bold, unapologetic. NOIR Leather & Smoke fuses the scent of Italian leather with smoky birch tar and dark patchouli. A rebellious fragrance for the modern gentleman who writes his own rules.',
                'short_description': 'Italian leather, smoky birch tar & dark patchouli.',
                'price': 225.00,
                'discount_price': 195.00,
                'size': '100ml',
                'gender': 'M',
                'fragrance_type': 'woody',
                'top_notes': 'Whiskey, Black Pepper, Cardamom',
                'heart_notes': 'Leather, Birch Tar, Geranium',
                'base_notes': 'Dark Patchouli, Guaiac Wood, Tonka Bean',
                'stock': 28,
                'is_featured': True,
                'badge': 'sale',
            },
            {
                'name': 'Velvet Peony Blush',
                'slug': 'velvet-peony-blush',
                'brand': brands['velvet-rose'],
                'category': categories['body-mist'],
                'description': 'Soft, feminine, and utterly charming. Velvet Peony Blush wraps you in clouds of fresh peony, sweet raspberry, and delicate musk. A gentle everyday fragrance that feels like a warm embrace.',
                'short_description': 'Fresh peony, sweet raspberry & delicate musk.',
                'price': 85.00,
                'size': '150ml',
                'gender': 'W',
                'fragrance_type': 'floral',
                'top_notes': 'Raspberry, Pear, Pink Pepper',
                'heart_notes': 'Peony, Rose, Lily',
                'base_notes': 'Musk, Cedarwood, Vanilla',
                'stock': 50,
                'badge': '',
            },
            {
                'name': 'Azzura Acqua Viva',
                'slug': 'azzura-acqua-viva',
                'brand': brands['azzura'],
                'category': categories['cologne'],
                'description': 'Pure Italian luxury. Acqua Viva is a vibrant fusion of Calabrian bergamot, neroli, and sparkling grapefruit over a base of Mediterranean herbs and white musk. Effortlessly fresh and eternally stylish.',
                'short_description': 'Calabrian bergamot, neroli & sparkling grapefruit.',
                'price': 195.00,
                'size': '100ml',
                'gender': 'M',
                'fragrance_type': 'citrus',
                'top_notes': 'Calabrian Bergamot, Grapefruit, Lemon Zest',
                'heart_notes': 'Neroli, Lavender, Rosemary',
                'base_notes': 'White Musk, Cedarwood, Ambergris',
                'stock': 30,
                'is_bestseller': True,
                'badge': '',
            },
            {
                'name': 'Étoile Nuit Éternelle',
                'slug': 'etoile-nuit-eternelle',
                'brand': brands['etoile'],
                'category': categories['eau-de-parfum'],
                'description': 'Under the eternal night sky. This captivating fragrance weaves together midnight jasmine, black vanilla, and starlit amber into a tapestry of dark beauty. For those who find their magic after dark.',
                'short_description': 'Midnight jasmine, black vanilla & starlit amber.',
                'price': 310.00,
                'size': '75ml',
                'gender': 'W',
                'fragrance_type': 'oriental',
                'top_notes': 'Star Anise, Black Currant, Bergamot',
                'heart_notes': 'Night Jasmine, Tuberose, Ylang-Ylang',
                'base_notes': 'Black Vanilla, Amber, Patchouli, Musk',
                'stock': 16,
                'is_featured': True,
                'badge': 'new',
            },
        ]

        created_count = 0
        for prod_data in products_data:
            _, created = Product.objects.get_or_create(
                slug=prod_data['slug'], defaults=prod_data
            )
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'  ✅ Created {created_count} products'))

        # ---- Coupons ----
        coupons_data = [
            {
                'code': 'WELCOME10',
                'discount_percentage': 10,
                'valid_from': timezone.now(),
                'valid_to': timezone.now() + timedelta(days=90),
                'min_purchase': 50,
                'max_uses': 500,
            },
            {
                'code': 'LUXE20',
                'discount_percentage': 20,
                'valid_from': timezone.now(),
                'valid_to': timezone.now() + timedelta(days=30),
                'min_purchase': 150,
                'max_uses': 100,
            },
            {
                'code': 'PREMIUM15',
                'discount_percentage': 15,
                'valid_from': timezone.now(),
                'valid_to': timezone.now() + timedelta(days=60),
                'min_purchase': 100,
                'max_uses': 200,
            },
        ]
        for coupon_data in coupons_data:
            Coupon.objects.get_or_create(code=coupon_data['code'], defaults=coupon_data)

        self.stdout.write(self.style.SUCCESS('  ✅ Created 3 coupons'))
        self.stdout.write(self.style.SUCCESS('\n🎉 Database seeded successfully!'))
        self.stdout.write('  Available coupon codes: WELCOME10, LUXE20, PREMIUM15')
