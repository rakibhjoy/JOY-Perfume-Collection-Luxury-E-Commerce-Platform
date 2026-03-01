# 🌸 JOY Perfume Collection — Luxury E-Commerce Platform

> A modern, full-featured luxury perfume e-commerce website built with **Django 5**, **Tailwind CSS**, **Alpine.js**, **GSAP**, **Swiper.js**, and **Lottie animations**. Inspired by **Dior / Chanel** luxury aesthetics with smooth Apple-like transitions.

![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django)
![Tailwind](https://img.shields.io/badge/Tailwind_CSS-3.x-38B2AC?style=for-the-badge&logo=tailwind-css)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

---

## 📑 Table of Contents

- [✨ Features Overview](#-features-overview)
- [🛠️ Tech Stack](#️-tech-stack)
- [📂 Project Structure](#-project-structure)
- [🚀 Getting Started](#-getting-started)
- [📄 All Pages & Routes](#-all-pages--routes)
- [🎨 Design System](#-design-system)
- [🛒 Shopping Cart System](#-shopping-cart-system)
- [👤 Authentication System](#-authentication-system)
- [📦 Order & Checkout System](#-order--checkout-system)
- [🎫 Coupon System](#-coupon-system)
- [🔍 Search & Filter System](#-search--filter-system)
- [❤️ Wishlist System](#️-wishlist-system)
- [🎬 Animations & Effects](#-animations--effects)
- [🌙 Dark Mode](#-dark-mode)
- [📱 Responsive Design](#-responsive-design)
- [🔧 Admin Panel](#-admin-panel)
- [📊 Database Models](#-database-models)
- [🔌 API Endpoints (AJAX)](#-api-endpoints-ajax)
- [📧 Newsletter System](#-newsletter-system)
- [🧪 Sample Data & Coupons](#-sample-data--coupons)
- [🤝 Contributing](#-contributing)
- [📜 License](#-license)

---

## ✨ Features Overview

### 🏪 E-Commerce Core
- ✅ Full product catalog with categories, brands, and detailed information
- ✅ Advanced filtering (category, brand, gender, fragrance type, price range)
- ✅ Sorting (price low/high, newest, name, bestselling)
- ✅ Paginated product listings (12 per page)
- ✅ Product detail pages with image zoom, fragrance notes, and tabbed content
- ✅ Related products suggestions
- ✅ Recently viewed products tracking

### 🛒 Cart & Checkout
- ✅ Session-based cart for anonymous users
- ✅ User-based cart for authenticated users
- ✅ Cart merging on login/register (session → user)
- ✅ AJAX add/update/remove without page reload
- ✅ Real-time cart badge counter in navbar
- ✅ Full checkout flow with billing & shipping forms
- ✅ Multiple payment methods (Cash on Delivery, Bank Transfer)
- ✅ Order notes support

### 👤 User Accounts
- ✅ Custom user model with extended profile fields
- ✅ Registration with first/last name, email
- ✅ Login with password show/hide toggle
- ✅ Profile dashboard with stats (orders, wishlist, reviews)
- ✅ Edit profile with avatar upload
- ✅ Change password
- ✅ Order history with status tracking
- ✅ Order detail with progress stepper

### 🎨 UI/UX
- ✅ Glassmorphism cards throughout
- ✅ Gold (#D4AF37) luxury accent color system
- ✅ GSAP hero animations with floating particles
- ✅ AOS scroll-triggered animations on all sections
- ✅ Swiper.js carousels (bestsellers, related products)
- ✅ Lottie animated perfume bottle
- ✅ Loading screen with gold spinner
- ✅ Scroll progress bar
- ✅ Toast notifications for all actions
- ✅ Image zoom on hover (product detail)
- ✅ Dark mode toggle with localStorage persistence
- ✅ Fully responsive mobile-first design
- ✅ Mobile drawer navigation
- ✅ Floating WhatsApp chat button
- ✅ Back-to-top button

### 🎫 Marketing
- ✅ Coupon/discount code system
- ✅ Flash sale countdown timer
- ✅ Product badges (New, Sale, Bestseller, Limited Edition)
- ✅ Newsletter subscription
- ✅ Free shipping over $100

### ⭐ Reviews & Wishlist
- ✅ Star rating review system (1-5)
- ✅ One review per user per product
- ✅ AJAX wishlist toggle
- ✅ Wishlist page with quick add-to-cart

---

## 🛠️ Tech Stack

| Technology | Purpose | Version |
|------------|---------|---------|
| **Python** | Backend language | 3.10+ |
| **Django** | Web framework | 5.2 |
| **Tailwind CSS** | Utility-first CSS (CDN) | 3.x |
| **Alpine.js** | Reactive UI components | 3.x |
| **GSAP** | Hero & scroll animations | 3.12.5 |
| **ScrollTrigger** | Scroll-based animations | 3.12.5 |
| **Swiper.js** | Touch-enabled carousels | 11.x |
| **AOS** | Animate On Scroll library | 2.3.4 |
| **Lottie** | SVG animations | Latest |
| **Pillow** | Image processing | 12.x |
| **django-crispy-forms** | Form rendering | 2.5 |
| **crispy-tailwind** | Tailwind form templates | 1.0 |
| **SQLite** | Development database | — |

---

## 📂 Project Structure

```
perfume/
├── manage.py                          # Django management script
├── requirements.txt                   # Python dependencies
├── db.sqlite3                         # SQLite database (auto-generated)
│
├── perfume_store/                     # Django project config
│   ├── __init__.py
│   ├── settings.py                    # All project settings
│   ├── urls.py                        # Root URL configuration
│   ├── wsgi.py                        # WSGI entry point
│   └── asgi.py                        # ASGI entry point
│
├── products/                          # Products app
│   ├── models.py                      # Product, Category, Brand, Review, Wishlist, Coupon, Newsletter, RecentlyViewed
│   ├── views.py                       # home, shop, product_detail, search, add_review, toggle_wishlist, wishlist, newsletter
│   ├── urls.py                        # 8 URL patterns
│   ├── admin.py                       # Full admin customization
│   └── management/commands/
│       └── seed_data.py               # Sample data seeder (12 products, 6 categories, 8 brands, 3 coupons)
│
├── cart/                              # Cart app
│   ├── models.py                      # Cart (user + session support)
│   ├── views.py                       # cart_view, add_to_cart, update_cart, remove_from_cart (all AJAX)
│   ├── urls.py                        # 4 URL patterns
│   ├── context_processors.py          # cart_count, cart_total, cart_items_nav (available in all templates)
│   └── admin.py
│
├── accounts/                          # Accounts app
│   ├── models.py                      # CustomUser (extends AbstractUser)
│   ├── views.py                       # register, login, logout, profile, edit_profile, change_password, order_history, order_detail
│   ├── forms.py                       # RegisterForm, LoginForm, ProfileForm (Tailwind-styled)
│   ├── urls.py                        # 8 URL patterns
│   └── admin.py                       # CustomUserAdmin
│
├── orders/                            # Orders app
│   ├── models.py                      # Order, OrderItem
│   ├── views.py                       # checkout, apply_coupon (AJAX), order_confirmation
│   ├── urls.py                        # 3 URL patterns
│   └── admin.py                       # OrderAdmin with inline items
│
├── templates/                         # All HTML templates
│   ├── base.html                      # Master template (~655 lines) — navbar, footer, scripts, animations
│   ├── home.html                      # Homepage — hero, featured, about, bestsellers, categories, countdown, newsletter
│   ├── shop.html                      # Shop page — filters sidebar, sort bar, product grid, pagination
│   ├── product_detail.html            # Product detail — image gallery/zoom, tabs, reviews, related
│   ├── cart.html                      # Shopping bag — items, quantity controls, order summary
│   ├── checkout.html                  # Checkout — billing/shipping form, payment, coupon, order summary
│   ├── order_confirmation.html        # Order confirmed — progress steps, order details
│   ├── search_results.html            # Search results — product grid, pagination
│   ├── wishlist.html                  # Wishlist — product grid with remove/add-to-cart
│   └── accounts/
│       ├── login.html                 # Sign in — password toggle
│       ├── register.html              # Create account — multi-field form
│       ├── profile.html               # Dashboard — sidebar nav, stats, info, recent orders
│       ├── edit_profile.html          # Edit profile — avatar upload, all fields
│       ├── change_password.html       # Change password — 3-field form
│       ├── order_history.html         # All orders — status icons, item previews, pagination
│       └── order_detail.html          # Order detail — progress stepper, items, totals, shipping
│
├── static/
│   ├── css/
│   │   └── custom.css                 # Custom CSS (glassmorphism, animations, scrollbar, zoom, toast, swiper overrides)
│   └── js/
│       └── main.js                    # JavaScript (loading screen, scroll progress, navbar, back-to-top, zoom, countdown, lazy load, counters, toast, addToCart, toggleWishlist)
│
└── media/                             # User-uploaded files (auto-created)
    ├── products/                      # Product images
    ├── categories/                    # Category images
    ├── brands/                        # Brand logos
    └── avatars/                       # User avatars
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/joy-perfume.git
cd joy-perfume

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows (Git Bash)
source venv/Scripts/activate
# Windows (CMD)
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run migrations
python manage.py makemigrations accounts products cart orders
python manage.py migrate

# 6. Seed sample data (12 products, categories, brands, coupons)
python manage.py seed_data

# 7. Create admin superuser
python manage.py createsuperuser
# Or non-interactive:
# DJANGO_SUPERUSER_PASSWORD=admin123 python manage.py createsuperuser --username admin --email admin@joy.com --noinput

# 8. Start development server
python manage.py runserver
```

### Access the Site

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000 | Homepage |
| http://127.0.0.1:8000/shop/ | Shop page |
| http://127.0.0.1:8000/admin/ | Django admin panel |

---

## 📄 All Pages & Routes

### Products App (`/`)
| Route | View | Template | Description |
|-------|------|----------|-------------|
| `/` | `home` | `home.html` | Homepage with hero, featured products, bestsellers, categories, countdown, newsletter |
| `/shop/` | `shop` | `shop.html` | Full shop with filter sidebar, sort bar, product grid (12/page) |
| `/product/<slug>/` | `product_detail` | `product_detail.html` | Product detail with image zoom, tabs, reviews, related |
| `/product/<slug>/review/` | `add_review` | — | POST: Submit product review (login required) |
| `/search/?q=<query>` | `search` | `search_results.html` | Search results across name, description, brand |
| `/wishlist/` | `wishlist_view` | `wishlist.html` | User's saved items (login required) |
| `/wishlist/toggle/<id>/` | `toggle_wishlist` | — | POST/AJAX: Add/remove from wishlist |
| `/newsletter/subscribe/` | `newsletter_subscribe` | — | POST/AJAX: Newsletter signup |

### Cart App (`/cart/`)
| Route | View | Template | Description |
|-------|------|----------|-------------|
| `/cart/` | `cart_view` | `cart.html` | Shopping bag with quantity controls & order summary |
| `/cart/add/` | `add_to_cart` | — | POST/AJAX: Add product to cart |
| `/cart/update/` | `update_cart` | — | POST/AJAX: Update item quantity |
| `/cart/remove/` | `remove_from_cart` | — | POST/AJAX: Remove item from cart |

### Accounts App (`/accounts/`)
| Route | View | Template | Description |
|-------|------|----------|-------------|
| `/accounts/register/` | `register_view` | `accounts/register.html` | User registration (merges session cart) |
| `/accounts/login/` | `login_view` | `accounts/login.html` | User login (merges session cart) |
| `/accounts/logout/` | `logout_view` | — | Logout and redirect to home |
| `/accounts/profile/` | `profile_view` | `accounts/profile.html` | Dashboard: stats, info, recent orders |
| `/accounts/profile/edit/` | `edit_profile` | `accounts/edit_profile.html` | Edit profile & avatar |
| `/accounts/profile/change-password/` | `change_password` | `accounts/change_password.html` | Change password form |
| `/accounts/orders/` | `order_history` | `accounts/order_history.html` | All orders with status |
| `/accounts/orders/<order_number>/` | `order_detail` | `accounts/order_detail.html` | Single order detail with progress tracker |

### Orders App (`/orders/`)
| Route | View | Template | Description |
|-------|------|----------|-------------|
| `/orders/checkout/` | `checkout` | `checkout.html` | Checkout form with billing, shipping, payment |
| `/orders/apply-coupon/` | `apply_coupon` | — | POST/AJAX: Validate & apply coupon code |
| `/orders/confirmation/<order_number>/` | `order_confirmation` | `order_confirmation.html` | Order success page |

### Admin
| Route | Description |
|-------|-------------|
| `/admin/` | Django admin panel (user: `admin`, pass: `admin123`) |

---

## 🎨 Design System

### Color Palette

| Color | Hex | Usage |
|-------|-----|-------|
| **Gold** | `#D4AF37` | Primary accent — buttons, headings, badges, links, borders |
| **Gold Light** | `#E8D48B` | Hover states, gradients |
| **Gold Dark** | `#B8960C` | Active states |
| **Beige** | `#F8F5F0` | Light backgrounds |
| **Burgundy** | `#6D1A36` | Secondary accent — gradients, badges |
| **Dark** | `#0F0F0F` | Primary background |
| **Dark Lighter** | `#1A1A1A` | Card backgrounds, footer |
| **Dark Card** | `#161616` | Elevated surfaces |
| **Soft White** | `#FAFAFA` | Light mode backgrounds |

### Typography

| Font | Family | Usage |
|------|--------|-------|
| **Playfair Display** | Serif | Headings, brand name, prices, product titles |
| **Inter** | Sans-serif | Body text, buttons, navigation, labels |

### CSS Utility Classes

| Class | Effect |
|-------|--------|
| `.glass` | Glassmorphism card (`rgba(255,255,255,0.05)` + blur 20px + border) |
| `.gold-glow` | Gold box-shadow glow effect |
| `.gold-glow-hover` | Gold glow on hover |
| `.gold-text-glow` | Gold text-shadow |
| `.gradient-text` | Gold gradient text (Playfair Display) |
| `.product-card` | Hover lift (-8px) + gold shadow + image scale |
| `.navbar-scrolled` | Compressed navbar with blur background |
| `.btn-shimmer` | Shimmer animation on buttons |

---

## 🛒 Shopping Cart System

### How It Works

1. **Anonymous Users**: Cart items stored using Django session key
2. **Authenticated Users**: Cart items linked to user account
3. **Cart Merge**: When a user logs in or registers, session cart items automatically merge into their user cart
4. **Duplicate Handling**: If same product exists in both carts, quantities are added together

### AJAX Operations

All cart operations use AJAX (no page reload):

```javascript
// Add to cart (from any page)
addToCart(productId, quantity)  // Defined in base.html

// Update quantity (cart page)
updateCartItem(itemId, newQuantity)  // Defined in cart.html

// Remove item (cart page)
removeCartItem(itemId)  // Defined in cart.html
```

### Context Processor

The cart context processor (`cart/context_processors.py`) provides these variables in **every template**:

| Variable | Type | Description |
|----------|------|-------------|
| `cart_count` | int | Total quantity of all items |
| `cart_total` | Decimal | Sum of all item subtotals |
| `cart_items_nav` | QuerySet | First 5 cart items (for navbar dropdown) |

### Shipping Logic
- **Free shipping**: Orders $100 or more
- **Standard shipping**: $10 for orders under $100

---

## 👤 Authentication System

### Custom User Model

Extends Django's `AbstractUser` with additional fields:

| Field | Type | Description |
|-------|------|-------------|
| `phone` | CharField | Phone number |
| `address` | TextField | Street address |
| `city` | CharField | City |
| `state` | CharField | State/Province |
| `zip_code` | CharField | ZIP/Postal code |
| `country` | CharField | Country (default: United States) |
| `avatar` | ImageField | Profile picture |
| `date_of_birth` | DateField | Birthday |

### Registration Flow
1. User fills out form (first name, last name, username, email, password)
2. Account created
3. Session cart automatically merged to user cart
4. User logged in and redirected to homepage
5. Welcome toast notification shown

### Login Flow
1. User enters credentials
2. Session cart items merged into user cart (quantities added for duplicates)
3. Redirected to `next` URL or homepage
4. Welcome back toast notification shown

### Profile Dashboard
- **Stats cards**: Total orders, wishlist count, review count
- **Personal info**: Name, email, phone, DOB
- **Shipping address**: Full address display
- **Recent orders**: Last 5 orders with status colors
- **Sidebar navigation**: Profile, Orders, Wishlist, Settings, Change Password

---

## 📦 Order & Checkout System

### Checkout Flow

```
Cart → Checkout → Order Confirmation
 (1)      (2)           (3)
```

1. **Cart Page**: Review items, update quantities, see subtotal/shipping/total
2. **Checkout Page**: Enter billing/shipping info, choose payment, apply coupon, place order
3. **Confirmation Page**: Order number, items summary, shipping address, animated success state

### Order Status Lifecycle

```
Pending → Confirmed → Processing → Shipped → Delivered
                                               ↓
                                           Cancelled
```

Each status is displayed with:
- Color-coded badges (yellow → blue → green)
- Status icons (clock → check → truck → delivered)
- Visual progress stepper (order detail page)

### Order Model Fields

| Field | Description |
|-------|-------------|
| `order_number` | Auto-generated unique ID (`ORD-XXXXXXXX`) |
| `user` | Linked to authenticated user |
| `full_name, email, phone` | Contact information |
| `address, city, state, zip_code, country` | Shipping address |
| `subtotal` | Sum of item prices |
| `shipping_cost` | $0 (free) or $10 |
| `discount_amount` | Coupon discount applied |
| `total_price` | Final amount (`subtotal + shipping - discount`) |
| `coupon` | Applied coupon (FK) |
| `status` | Current order status |
| `payment_method` | `cod` or `bank` |
| `note` | Customer order notes |

---

## 🎫 Coupon System

### How Coupons Work

1. User clicks "Have a coupon?" on checkout page
2. Enters coupon code and clicks "Apply"
3. AJAX request validates the code
4. If valid → coupon saved in session, success message shown
5. On order placement → discount calculated and applied to total

### Coupon Validation Rules
- ✅ Code must exist in database
- ✅ Coupon must be active (`is_active = True`)
- ✅ Current date must be between `valid_from` and `valid_to`
- ✅ Usage count must be below `max_uses`

### Sample Coupons

| Code | Discount | Min Purchase | Valid For |
|------|----------|-------------|-----------|
| `WELCOME10` | 10% off | $50 | 90 days |
| `JOY20` | 20% off | $150 | 30 days |
| `PREMIUM15` | 15% off | $100 | 60 days |

---

## 🔍 Search & Filter System

### Search
- Full-text search across **product name**, **description**, and **brand name**
- Available from the navbar search bar (expandable) on every page
- Paginated results (12 per page)
- Shows result count: `"X results for 'query'"`

### Shop Filters

| Filter | Type | Options |
|--------|------|---------|
| **Category** | Dropdown links | Eau de Parfum, Eau de Toilette, Cologne, Body Mist, Gift Sets, Niche Collection |
| **Brand** | Dropdown links | Maison JOY, NOIR Paris, Velvet & Rose, Oud Royal, Azzura, Étoile, Saffron & Silk, Cascade |
| **Gender** | Radio buttons | Men, Women, Unisex |
| **Fragrance Type** | Radio buttons | Woody, Floral, Citrus, Oriental, Fresh, Spicy |
| **Price Range** | Min/Max inputs | Custom range |

### Sorting Options
| Value | Sort By |
|-------|---------|
| `newest` | Date added (newest first) — **default** |
| `price_low` | Price (low to high) |
| `price_high` | Price (high to low) |
| `name` | Name (A-Z) |
| `bestselling` | Bestseller flag |

---

## ❤️ Wishlist System

- **Toggle**: Click heart icon on any product card or detail page
- **AJAX**: No page reload — instant add/remove with toast notification
- **Authentication**: Login required (redirects to login if anonymous)
- **Unique**: One wishlist entry per user per product
- **Wishlist Page**: Grid of saved items with remove button and add-to-cart overlay
- **Badge**: Heart icon shows in navbar for authenticated users

---

## 🎬 Animations & Effects

### GSAP (GreenSock Animation Platform)
- **Hero text animation**: Sequenced fade-up with stagger for title, subtitle, and CTA buttons
- **Floating gold particles**: Animated particles in hero section
- **ScrollTrigger**: Parallax effects on about section

### AOS (Animate On Scroll)
Applied to virtually every section with these presets:
- `data-aos="fade-up"` — Most common, cards and sections
- `data-aos="fade-right"` / `data-aos="fade-left"` — Split layouts
- `data-aos="zoom-in"` — Feature highlights
- **Config**: Duration 800ms, easing ease-out-cubic, once: true, offset: 80px

### Swiper.js Carousels
- **Bestsellers carousel** (home page): 4 slides, autoplay, loop, navigation arrows, pagination dots
- **Related products** (product detail): 4 slides, similar config

### Lottie Animations
- **Perfume bottle animation** in the About section on homepage
- Loaded from LottieFiles CDN

### CSS Animations
| Animation | Element | Effect |
|-----------|---------|--------|
| `spin` | Loading spinner | 360° rotation |
| `float` | Hero elements | Gentle up/down floating |
| `glow` | Gold elements | Pulsing box-shadow |
| `shimmer` | Buttons/badges | Sliding highlight effect |
| `slideUp` | Page content | Entrance animation |
| `fadeIn` | Sections | Opacity transition |
| `particleFloat` | Gold particles | Float upward and fade |
| `fadeOut` | Toast messages | Auto-dismiss after 3s |

### Interactive Effects
- **Image zoom**: Hover over product detail image → 1.5x zoom following cursor position
- **Product card hover**: Lift -8px + gold shadow + image scale 1.08 + overlay fade-in
- **Navbar shrink**: Scroll down → navbar compresses with blur background
- **Cart badge pulse**: Scale animation when item count updates
- **Loading screen**: Full-screen gold spinner → fade out on page load
- **Scroll progress bar**: Gold gradient bar at top of viewport

---

## 🌙 Dark Mode

### Implementation
- Built with **Alpine.js** `x-data` on the `<html>` element
- Toggle button in navbar (sun/moon icon)
- State persisted in `localStorage`
- Tailwind's `dark:` class variant enabled

### Toggle Code
```javascript
// Alpine.js data binding on <html>
x-data="{ darkMode: localStorage.getItem('darkMode') === 'true' }"
:class="{ 'dark': darkMode }"

// Toggle button
@click="darkMode = !darkMode; localStorage.setItem('darkMode', darkMode)"
```

> **Note**: The site defaults to a dark luxury theme. The dark mode toggle enables a "light" variant for sections where configured.

---

## 📱 Responsive Design

### Breakpoints (Tailwind defaults)
| Breakpoint | Min Width | Usage |
|------------|-----------|-------|
| `sm` | 640px | Mobile landscape |
| `md` | 768px | Tablets |
| `lg` | 1024px | Desktop |
| `xl` | 1280px | Large desktop |

### Mobile-Specific Features
- **Hamburger menu** → Full-screen drawer navigation
- **Expandable search bar** in navbar
- Product grids: 1 column (mobile) → 2 columns (sm) → 3-4 columns (lg)
- Filter sidebar: Full-width on mobile
- Checkout form: Single column on mobile
- Touch-friendly Swiper carousels with swipe gestures

---

## 🔧 Admin Panel

Access at `/admin/` with your superuser credentials.

### Customized Admin Views

| Model | Features |
|-------|----------|
| **Product** | Fieldsets (basic, pricing, details, notes, images, inventory, status, SEO), list filters, search, prepopulated slug |
| **Category** | Prepopulated slug, list display with product count |
| **Brand** | Prepopulated slug, logo preview |
| **Review** | List display (user, product, rating, date), list filters |
| **Wishlist** | User/product display |
| **Coupon** | All fields displayed, active filter |
| **Newsletter** | Email, date, active status |
| **Order** | Fieldsets, inline OrderItems, status/payment filters, search by order number |
| **Cart** | User/session, product, quantity display |
| **CustomUser** | Standard user admin + custom fields (phone, address, avatar, DOB) |

---

## 📊 Database Models

### Entity Relationship

```
CustomUser ──┬── Cart (1:M)
             ├── Wishlist (1:M)
             ├── Review (1:M)
             ├── Order (1:M)
             └── RecentlyViewed (1:M)

Product ──┬── Category (M:1)
          ├── Brand (M:1)
          ├── Review (1:M)
          ├── Wishlist (1:M)
          ├── Cart (1:M)
          ├── OrderItem (1:M)
          └── RecentlyViewed (1:M)

Order ──┬── OrderItem (1:M)
        └── Coupon (M:1, nullable)
```

### Model Summary

| Model | App | Fields | Key Features |
|-------|-----|--------|--------------|
| `CustomUser` | accounts | 9 extra fields | Extends AbstractUser, avatar, full address |
| `Category` | products | 5 fields | Auto-slug, image |
| `Brand` | products | 4 fields | Auto-slug, logo |
| `Product` | products | 25 fields | 3 choices, 4 images, computed properties |
| `Review` | products | 5 fields | Unique per user-product, 1-5 rating |
| `Wishlist` | products | 3 fields | Unique per user-product |
| `Coupon` | products | 8 fields | Date validation, usage limit, min purchase |
| `NewsletterSubscriber` | products | 3 fields | Unique email |
| `RecentlyViewed` | products | 4 fields | User or session based |
| `Cart` | cart | 5 fields | User or session based, subtotal property |
| `Order` | orders | 18 fields | Auto order_number, 6 statuses, 2 payment methods |
| `OrderItem` | orders | 4 fields | Subtotal property |

---

## 🔌 API Endpoints (AJAX)

All AJAX endpoints use POST with CSRF token:

| Endpoint | Purpose | Request Body | Response |
|----------|---------|-------------|----------|
| `POST /cart/add/` | Add to cart | `product_id`, `quantity` | `{status, message, cart_count, cart_total}` |
| `POST /cart/update/` | Update quantity | `item_id`, `quantity` | `{status, cart_count, subtotal, shipping, total, item_subtotal}` |
| `POST /cart/remove/` | Remove item | `item_id` | `{status, message, cart_count, subtotal, shipping, total}` |
| `POST /wishlist/toggle/<id>/` | Toggle wishlist | — | `{status: 'added'/'removed', message}` |
| `POST /newsletter/subscribe/` | Newsletter signup | `email` | `{status, message}` |
| `POST /orders/apply-coupon/` | Apply coupon | `coupon_code` | `{status, message, discount_percentage}` |

### CSRF Token Usage
```javascript
// Token extracted from cookie (defined in base.html)
const csrftoken = getCookie('csrftoken');

// Include in all AJAX requests
headers: {
    'X-CSRFToken': csrftoken,
    'X-Requested-With': 'XMLHttpRequest',
}
```

---

## 📧 Newsletter System

- **Subscription form** in footer (available on every page)
- **Homepage section** with dedicated newsletter CTA
- **AJAX submission** — no page reload
- **Duplicate detection** — shows "already subscribed" message
- **Admin management** — view/export subscribers from admin panel
- **Toast notifications** for success/error states

---

## 🧪 Sample Data & Coupons

### Seed Command
```bash
python manage.py seed_data
```

This creates:

**6 Categories**: Eau de Parfum, Eau de Toilette, Cologne, Body Mist, Gift Sets, Niche Collection

**8 Brands**: Maison JOY, NOIR Paris, Velvet & Rose, Oud Royal, Azzura, Étoile, Saffron & Silk, Cascade

**12 Products**:
| Product | Brand | Category | Price | Badge |
|---------|-------|----------|-------|-------|
| Midnight Noir Intense | NOIR Paris | Eau de Parfum | ~~$285~~ $245 | Bestseller |
| Rose Velvet Dream | Velvet & Rose | Eau de Parfum | $320 | New |
| Oud Royale Supreme | Oud Royal | Niche Collection | ~~$450~~ $395 | Limited |
| Mediterranean Blue | Azzura | Eau de Toilette | $175 | Bestseller |
| Étoile D'Or | Étoile | Eau de Parfum | ~~$350~~ $299 | Sale |
| Saffron Silk Elixir | Saffron & Silk | Niche Collection | $395 | New |
| Cascade Fresh | Cascade | Eau de Toilette | $145 | New |
| Maison JOY No.5 | Maison JOY | Eau de Parfum | $380 | Bestseller |
| NOIR Leather & Smoke | NOIR Paris | Cologne | ~~$225~~ $195 | Sale |
| Velvet Peony Blush | Velvet & Rose | Body Mist | $85 | — |
| Azzura Acqua Viva | Azzura | Cologne | $195 | — |
| Étoile Nuit Éternelle | Étoile | Eau de Parfum | $310 | New |

**3 Coupons**: WELCOME10 (10%), JOY20 (20%), PREMIUM15 (15%)

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ and ☕ — JOY Perfume Collection E-Commerce**

*Django • Tailwind CSS • Alpine.js • GSAP • Swiper.js*

</div>
