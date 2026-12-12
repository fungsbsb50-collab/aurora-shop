# Aurora Project Task Tracker (`TASK.md`)

> **Current Phase:** Phase 1 — Planning, Architecture & Core Specs (MVP v1.0.0)  
> **Stack:** Next.js · Python · Supabase · Bilingual (`EN` / `ZH`)

---
## 1.
- [x] `LOGO.md` — Curved "A" SVG emblem & brand wordmark

## 2. Frontend Component Specs (`project_docs/component/`)

- [x] `DESIGN_TOKENS.md` — 5 theme modes (`Light`, `Dark`, `Aurora`, `Neon Kowloon`, `Auto`), colors & typography
- [x] `ICONS.md` — 12-icon catalog, stroke rules, `useDeviceType` sizing & `lib/theme.ts` mapping
<<<<<<< HEAD
- [x] `BUTTONS.md` — Primary CTA, secondary/ghost, icon buttons, loading & sold-out states
- [x] `INPUTS.md` — Text inputs, search bar, size pills (`S/M/L/XL`), quantity steppers & validation
=======
- [ ] `BUTTONS.md` — Primary CTA, secondary/ghost, icon buttons, loading & sold-out states
- [ ] `INPUTS.md` — Text inputs, search bar, size pills (`S/M/L/XL`), quantity steppers & validation
>>>>>>> main
- [ ] `NAVIGATION.md` — Top navbar (logo, links, `EN/ZH` toggle, theme switcher, cart badge) & mobile drawer
- [ ] `PRODUCT_CARD.md` — Apparel photo frame, `HK$` pricing, real-time stock badges & quick-add
- [ ] `CART_DRAWER.md` — Slide-over draft cart, item/size summary, live stock alerts & checkout trigger
- [ ] `FEEDBACK.md` — Toasts, size-guide modal, empty states & skeleton loaders

---

## 3. Database Architecture (`project_docs/database_docs/`)

- [ ] **Schema & Normalization** — Products, variants/sizes, stock levels, draft carts, orders & translation tables (`EN`/`ZH`)
- [ ] **Zero-Overselling Logic** — PostgreSQL atomic stock deduction / row-level locking (`FOR UPDATE`) functions
- [ ] **Security & Access (RLS)** — Supabase Row-Level Security policies for public catalog vs. user cart/orders
- [ ] **Realtime Inventory** — Supabase Realtime subscription setup for live UI stock updates
- [ ] **Seed Data** — Initial apparel items, sizes, and Aurora Series collection entries for MVP testing

---

## 4. Core System & Foundation (`src/lib/` & App Shell)

- [ ] `lib/theme.ts` — Theme tokens, `Auto` route-detection rule (`/collections/aurora` vs. standard routes) & `localStorage` persistence
- [ ] `hooks/useDeviceType.ts` — Semantic device detection (`mobile` | `tablet` | `desktop`)
- [ ] `lib/date.ts` — Date formatting, relative time, and timezone/HKT date helpers (`EN` / `ZH`)
- [ ] `lib/currency.ts` — Dollar/currency conversion & price formatting (`HK$` / `USD` / exchange rate rules)
- [ ] **i18n (`EN` / `ZH`)** — Language switcher and translation dictionary setup
- [ ] **Supabase Client** — Auth, database queries, and Realtime channel configuration

---

## 5. MVP Storefront Pages (`Phase 1 Implementation`)

- [ ] **Home & Catalog (`/`, `/shop`)** — Product grid, category filters (`ICONS.md`), and live stock indicators
- [ ] **Aurora Series (`/collections/aurora`)** — Signature atmospheric Aurora theme showcase
- [ ] **Product Detail (`/products/[slug]`)** — Size selection, live stock status, and add-to-draft-cart flow
- [ ] **Draft Cart & Checkout (`/cart`)** — Real-time stock verification before order confirmation

---

## Notes & Workflow
- **Branching**: Create feature/doc branches from `main` (e.g., `docs/added_md`, `feat/ui-components`) and merge via Pull Request.