# Aurora Icon System (`ICONS.md`)

> **Design Style:** Minimal Line Art · `24×24` ViewBox · `1.6px` Stroke · Theme-Driven (`lib/theme.ts`) · Device-Responsive (`useDeviceType`)

---

## 1. 12-Icon Core Catalog

### Apparel & Category Icons (8)
| Icon Name      | Component            | Visual Description                              | Usage                          |
| :------------- | :------------------- | :---------------------------------------------- | :----------------------------- |
| **T-Shirt**    | `<TShirtIcon />`     | Minimal crew-neck short-sleeve tee              | Tops / T-Shirts category       |
| **Dress**      | `<DressIcon />`      | Sleeveless V-neck A-line dress                  | Dresses / One-piece category   |
| **Trousers**   | `<TrousersIcon />`   | Straight-leg pants with front pocket lines      | Bottoms / Pants category       |
| **Jacket**     | `<JacketIcon />`     | Collared zip/button jacket with slanted pockets | Outerwear / Jackets category   |
| **Sneaker**    | `<SneakerIcon />`    | Low-top lace-up athletic shoe profile           | Footwear / Shoes category      |
| **Handbag**    | `<HandbagIcon />`    | Structured tote/handbag with top handle & clasp | Bags category                  |
| **Bucket Hat** | `<BucketHatIcon />`  | Soft-brim downward bucket hat                   | Headwear / Hats category       |
| **Sunglasses** | `<SunglassesIcon />` | Classic rectangular/wayfarer frame eyewear      | Eyewear / Accessories category |

### Storefront & Navigation Icons (4)
| Icon Name    | Component        | Visual Description                          | Usage                              |
| :----------- | :--------------- | :------------------------------------------ | :--------------------------------- |
| **Search**   | `<SearchIcon />` | Minimal magnifying glass with angled handle | Header search trigger & search bar |
| **Wishlist** | `<HeartIcon />`  | Clean geometric heart outline               | Save to wishlist / favorites       |
| **Cart**     | `<CartIcon />`   | Minimalist shopping trolley with two wheels | Draft cart drawer trigger          |
| **Account**  | `<UserIcon />`   | Circular avatar frame with head & shoulders | Member profile / login             |

---

## 2. Visual & Stroke Specifications

- **Grid & ViewBox**: `viewBox="0 0 24 24"` with `2px` safe optical padding.
- **Stroke Weight**: `1.6px` (pairs cleanly with Aurora's `200–300` Thin/Light typography).
- **Line Caps & Joins**: `strokeLinecap="round"`, `strokeLinejoin="round"`, `fill="none"`.
- **Device Size Mapping (`useDeviceType`)**:
  - `mobile`: `20px` default (comfortable touch targets & compact mobile headers/drawers)
  - `tablet`: `22px` default (balanced medium viewport scaling)
  - `desktop`: `24px` default (crisp desktop navigation, filters & catalog controls)
  - Explicit `size` prop still overrides the device default when a specific pixel size is needed (e.g., `16px` inside a tight inline pill or `32px` in an empty state).

---

## 3. Theme Color Mapping (`lib/theme.ts`)

Icon colors are centralized in `lib/theme.ts` so components stay decoupled from raw hex values:

```ts
export type ColorTheme = "light" | "dark" | "aurora" | "neon";
export type ThemePreference = ColorTheme | "auto";
export type DeviceType = "mobile" | "tablet" | "desktop";

export const ICON_THEMES = {
  light:  { type: "solid",    color: "#111111" },
  dark:   { type: "solid",    color: "#FFFFFF" },
  aurora: { type: "gradient", stops: ["#A78BFA", "#60A5FA", "#22D3EE"] },
  neon:   { type: "gradient", stops: ["#FF2E9A", "#FFE600", "#00FFC8"] },
} as const;
```