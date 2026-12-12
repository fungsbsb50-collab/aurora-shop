# Aurora Navigation System (`NAVIGATION.md`)

> **Style:** `font-light` (`200–300`) · `tracking-[0.08em]` · Sticky Header (`top-0 z-50`) · Theme-Driven (`lib/theme.ts`) · Device-Split (`useDeviceType`)

---

## 1. Component Split & Device Architecture (`useDeviceType`)

`<Navbar />` is mounted once in `app/layout.tsx` and delegates rendering to three dedicated components based on `useDeviceType()`:

| Device (`useDeviceType`) | Component        | Top Bar                                                                                           | Menu Pattern                                                            | Visual Assets                                |
| :----------------------- | :--------------- | :------------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------- | :------------------------------------------- |
| **`desktop`**            | `<DesktopNav />` | `64px` · Logo, primary links, right utilities (`Search`, `Heart`, `Cart`, `User`, `EN/中`, Theme) | Click-to-open **Mega Menu** (only for catalog hubs like `Women`, `Men`) | **Yes** (Aurora Series promo card)           |
| **`tablet`**             | `<TabletNav />`  | `64px` · `[☰]` trigger, Logo, right utilities (`Search`, `Heart`, `Cart`, `User`)                 | **Full-screen Hamburger Menu** with multi-layer drill-down              | **Yes** (Category / Aurora Series visuals)   |
| **`mobile`**             | `<MobileNav />`  | `56px` · `[☰]` trigger, centered Logo, `Search`, `Cart`                                           | **Full-screen Hamburger Menu** with multi-layer drill-down              | **No** (text-only for speed & clean spacing) |

> **Egress Rule:** Do **not** include `"View All"` links (e.g., *View All Clothes*, *View All Tops*) anywhere in the navigation. Every catalog entry point must resolve to a specific subcategory route to prevent broad, high-egress product queries.

---

## 2. Desktop Mega Menu (`<DesktopNav />`)

- **Click-to-Open Triggers**: Only designated catalog items (`hasMegaMenu: true`, e.g., `Women`, `Men`) open the mega menu on click. Direct links (`New Arrivals`, `Sale`, `Sustainability`, `Journal`) navigate immediately.
- **Panel Structure** (`THEMES[activeTheme].surface`):
  - **4 Category Columns**: `Tops`, `Bottoms`, `Outerwear`, `Shoes & Accessories` — containing specific subcategory links only.
  - **Right Promo Card**: Featured `AURORA SERIES` imagery + CTA.
  - **Footer Strip**: Support link + shipping notice (`EN` / `繁體中文`).

---

## 3. Full-Screen Hamburger Menu (`<TabletNav />` & `<MobileNav />`)

Both tablet and mobile use a **full-screen overlay** (`fixed inset-0 z-50`) styled with `THEMES[activeTheme].canvas` so thin typography and `0.08em` tracking have generous breathing room.

### 3-Layer Drill-Down Flow
```text
Root (Layer 0)  ──▶  First Layer (e.g., Men)  ──▶  Second Layer (e.g., Tops)  ──▶  Category Page
```

- **Root (`Layer 0`)**: Primary nav items (`Women ▸`, `Men ▸`, `New Arrivals`, `Sale`, `Sustainability`, `Journal`), plus bottom utilities (`EN | 繁體中文`, 5-mode Theme Switcher, and `Account` / `Wishlist` on mobile).
- **First Layer (`Layer 1`)**: Category groups under the selected hub (e.g., `Tops ▸`, `Bottoms ▸`, `Outerwear ▸`, `Shoes & Accessories ▸`).
  - *Tablet only*: Displays an accompanying featured image card alongside the list.
- **Second Layer (`Layer 2`)**: Leaf subcategory links (e.g., `T-Shirts & Tops`, `Shirts & Blouses`, `Knitwear & Sweaters`, `Hoodies & Sweatshirts`). Clicking a leaf link navigates to the destination page and closes the menu.
- **Back Navigation**: Layers 1 and 2 display a `< Back` button on the top-left of the overlay header to return to the previous layer (`Layer 2 → Layer 1 → Root`), with the current layer title centered and `×` on the top-right.

---

## 4. Dismiss & Escape Rules

| Trigger                          | Desktop Mega Menu |      Tablet Hamburger      |      Mobile Hamburger      |
| :------------------------------- | :---------------: | :------------------------: | :------------------------: |
| **`Esc` key**                    |    Closes menu    | Closes menu & resets stack | Closes menu & resets stack |
| **Click `×` icon**               |    Closes menu    | Closes menu & resets stack | Closes menu & resets stack |
| **Click outside menu**           |    Closes menu    |    *N/A (full-screen)*     |    *N/A (full-screen)*     |
| **Route change (`usePathname`)** |    Closes menu    | Closes menu & resets stack | Closes menu & resets stack |

- **Scroll Lock**: Apply `overflow-hidden` to `document.body` while the full-screen Hamburger menu is open on `tablet` or `mobile`.

---

## 5. Navigation State & Schema

```ts
export interface NavCategoryLeaf {
  labelEn: string;
  labelZh: string;
  href: string;
}

export interface NavCategoryGroup {
  id: string;
  labelEn: string;
  labelZh: string;
  items: NavCategoryLeaf[]; // Leaf links only (no "View All")
}

export interface NavItem {
  id: string;
  labelEn: string;
  labelZh: string;
  href?: string;            // Present for direct links
  hasMegaMenu?: boolean;    // True for hubs like Women / Men
  groups?: NavCategoryGroup[];
  promoImage?: string;      // Rendered on Desktop & Tablet only
}
```

- **Drill-Down State (`Tablet` & `Mobile`)**: Track active depth with a lightweight stack (`menuStack: string[]`):
  - `[]` → `Root`
  - `["men"]` → `First Layer` (`Men`)
  - `["men", "tops"]` → `Second Layer` (`Tops`)
  - `< Back` executes `menuStack.slice(0, -1)`.