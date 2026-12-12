# Aurora Button System (`BUTTONS.md`)

> **Style:** `font-light` (`200–300`) · `tracking-[0.08em]` · Theme-Driven (`lib/theme.ts`) · Device-Scaled (`useDeviceType`)

---

## 1. Button Variants

| Variant           | Purpose                                          | `lib/theme.ts` Key / Tailwind Style                                             | Typical Storefront Use                               |
| :---------------- | :----------------------------------------------- | :------------------------------------------------------------------------------ | :--------------------------------------------------- |
| **Primary**       | Main conversion or confirmation action           | `THEMES[theme].buttonPrimary`                                                   | `Add to Cart` / `加入購物車`, `Checkout` / `結帳`    |
| **Secondary**     | Supporting action alongside a Primary button     | `THEMES[theme].buttonSecondary`                                                 | `View Size Guide` / `尺寸表`, `Save` / `儲存`        |
| **Ghost**         | Low-weight utility or inline navigation trigger  | `bg-transparent hover:bg-white/5` (dark) / `hover:bg-black/5` (light)           | `Clear` / `清除`, `Reset to Auto` / `恢復自動`       |
| **Aurora Accent** | Featured collection or signature action          | `bg-gradient-to-r from-[#38BDF8] via-[#818CF8] to-[#F472B6]` border/glow        | `Explore Aurora Series` / `探索極光系列`             |
| **Icon Button**   | Compact action triggered by an icon (`ICONS.md`) | `<IconButton>` wrapper (`inline-flex items-center justify-center rounded-full`) | Header controls, close drawer (`×`), wishlist toggle |

---

## 2. Interactive & Inventory States

- **Base**: `inline-flex items-center justify-center rounded-xl font-light tracking-[0.08em] transition duration-200`
- **Active / Pressed**: `active:scale-[0.98]`
- **Focus**: `focus-visible:outline-2 focus-visible:outline-offset-2`
- **Loading**: Render spinner, disable click to prevent double-submits, keep button width stable.
- **Disabled / Sold Out**: `disabled:opacity-45 disabled:cursor-not-allowed`. When out of stock, display `Sold Out` / `已售罄` explicitly.

---

## 3. Sizing & Device Rules (`useDeviceType`)

- **`mobile`**: `min-h-[44px] px-4 text-sm` (comfortable touch target, full-width CTAs in drawers); `20px` icon size.
- **`tablet`**: `min-h-[42px] px-5 text-[15px]`; `22px` icon size.
- **`desktop`**: `min-h-[40px] px-6 text-[15px]`; `24px` icon size.
- **Bilingual & Numbers**: Use `tabular-nums` for counts/prices (e.g., `Cart (2)`) and allow horizontal breathing room so `EN` / `繁體中文` labels never clip.

---

## 4. Accessibility & Icon Button Composition

- Use native `<button type="button">` (or `type="submit"` in forms).
- Every `<IconButton>` requires a bilingual `label` prop mapped to `aria-label`:

```tsx
<IconButton label="Shopping Cart" onClick={handleOpenCart}>
  <CartIcon/>
</IconButton>
```