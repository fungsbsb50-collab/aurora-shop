# Aurora Project - MVP (Minimum Viable Product)

## 🎯 1. Project Objective

- Build a functional online clothing shop.
- Allow users to browse, select sizes, manage a cart, and place orders.
- Implement multi-language translation for a wider audience.

---

## 📦 2. Core Features (Must-Have)

### A. Translation (i18n)

- [ ] **Language Toggle**: Button in the Navbar to switch between EN / ZH.
- [ ] **Static UI Translation**: All buttons, labels, and headings change instantly.
- [ ] **Dynamic Data Translation**: Product names and descriptions display in the selected language.

### B. Product Catalog (Frontend)

- [ ] **Homepage**: Hero section + Featured clothing grid.
- [ ] **Product Card**: Displays image, name, and price.
- [ ] **Product Detail Page**:
  - Displays large image and description.
  - **Size Selector**: S, M, L, XL.
- [ ] **Category Filter**: Tabs or buttons to filter (e.g., Tops, Bottoms).

### C. Shopping Cart (Draft Order System)

- [ ] **Add to Cart**: Send item + size to backend to create/update a Draft Order.
- [ ] **Cart Persistence**: supabase store the draft order
- [ ] **Cart UI**: Slide-out drawer to view items fetched from the backend.
- [ ] **Cart Actions**: Send `PUT`/`DELETE` requests to update quantities.
- [ ] **Total Price**: Backend calculates the total to prevent frontend price tampering.

### D. Backend & Database (API)

- [ ] **Product API**: `GET /products` & `GET /products/{id}`.
- [ ] **Order API**: `POST /orders` (receives cart data).
- [ ] **Database Tables**:
  - `products` (id, name, price, stock, sizes).
  - `orders` (id, total_price, created_at).
- [ ] **Supabase SQL Function**: Secure stock deduction to prevent overselling.

---

## ❌ 3. Out of Scope (Will NOT build in MVP)

- [ ] User Authentication (Login/Register).
- [ ] Payment Gateway (Stripe/PayPal).
- [ ] Real-time inventory (WebSockets).
- [ ] Admin Dashboard (Manage products via Supabase Dashboard for now).

---

## 🛠️ 4. Tech Stack

- **Frontend**: Next.js, Tailwind CSS, `next-intl`
- **Backend**: Python (FastAPI)
- [ ] **Database**: Supabase (Cloud PostgreSQL)

---

## 🏆 5. Success Criteria

- [ ] User can switch languages and UI updates.
- [ ] User can browse, add item with size to cart, and checkout.
- [ ] Order is successfully saved in Supabase database.
