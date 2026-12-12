# Aurora Input System (`INPUTS.md`)

> **Style:** `font-light` (`200–300`) · `tracking-[0.08em]` · Theme-Driven (`lib/theme.ts`) · Device-Scaled (`useDeviceType`)

---

## 1. Input Variants

| Variant              | HTML Element / Type                                        | Tailwind / Theme Key                                              | Typical Storefront Use                           |
| :------------------- | :--------------------------------------------------------- | :---------------------------------------------------------------- | :----------------------------------------------- |
| **Text Input**       | `<input type="text \| email \| password \| tel" />`        | Tailwind layout + `THEMES[theme].input`                           | Login, checkout shipping address, promo code     |
| **Search Input**     | `<input type="search" />`                                  | Leading `<SearchIcon />` + trailing clear `<IconButton>`          | Storefront & catalog search                      |
| **Textarea**         | `<textarea />`                                             | `min-h-[96px] resize-y` + `THEMES[theme].input`                   | Delivery notes, gift message, customer inquiries |
| **Size Selector**    | Radio group (`<input type="radio" className="sr-only" />`) | Outlined pills (`S`, `M`, `L`, `XL`) using `THEMES[theme].subtle` | Apparel size selection on product pages          |
| **Quantity Stepper** | Numeric `<input>` + `-` / `+` buttons                      | Bordered group, `tabular-nums`, capped by live stock              | Product detail & draft cart quantity control     |

---

## 2. Interactive & Validation States

- **Default**: Applied via `THEMES[theme].input` (sets background, text color, placeholder color, border, focus border, and caret color).
- **Error / Invalid**: Override border with `border-[#EF4444] focus:border-[#EF4444]` and render an inline bilingual error message (`text-xs text-[#EF4444]`) with `aria-invalid="true"`.
- **Disabled / Sold Out**: `disabled:opacity-45 disabled:cursor-not-allowed`. Out-of-stock **Size Selector** pills add `line-through` so availability is not conveyed by color alone.

---

## 3. Browser Reset (`globals.css`) vs. Tailwind Styling

Use `globals.css` (`@layer base`) **only** to strip native browser defaults. All visual styling (colors, padding, radii, typography) stays in TailwindCSS and `lib/theme.ts`.

```css
/* app/globals.css */
@layer base {
  input,
  textarea {
    appearance: none;
    -webkit-appearance: none;
    font: inherit;
    outline: none;
  }

  /* Hide native number spinners for custom Quantity Stepper */
  input[type="number"]::-webkit-inner-spin-button,
  input[type="number"]::-webkit-outer-spin-button {
    -webkit-appearance: none;
    margin: 0;
  }

  input[type="number"] {
    -moz-appearance: textfield;
  }
}
```

- **Component Usage (Tailwind + `lib/theme.ts`)**:
```tsx
  <input
    className={`w-full rounded-md px-3 font-light tracking-[0.08em] transition duration-200 ${THEMES[activeTheme].input}`}
  />
```
- **Native Dark Controls**: Apply `[color-scheme:dark]` on the root wrapper for `aurora`, `dark`, and `neon` themes, and `[color-scheme:light]` for `light`.

---

## 4. Sizing & Device Rules (`useDeviceType`)

| Device    | Tailwind Classes          | Notes                                                                 |
| :-------- | :------------------------ | :-------------------------------------------------------------------- |
| `mobile`  | `h-11 text-base` (`16px`) | `16px` prevents iOS Safari auto-zoom on focus; comfortable tap height |
| `tablet`  | `h-[42px] text-[15px]`    | Balanced padding for touch and keyboard use                           |
| `desktop` | `h-10 text-[15px]`        | Crisp compact density for forms and catalog filters                   |

- **Textarea**: Default `rows={4}`, `resize-y` only (prevents breaking grid layouts).
- **Quantity Stepper**: Disable `+` when `value >= availableStock`, and show a `text-[#F59E0B]` low-stock hint when 1–2 pieces remain.

---

## 5. Accessibility & Composition

- Always pair every `<input>` and `<textarea>` with a visible `<label htmlFor="...">` (never rely on `placeholder` alone).
- Link helper or validation error text via `aria-describedby` so screen readers announce errors immediately.
- Support `EN` and `繁體中文` labels/placeholders cleanly without fixed-width truncation.