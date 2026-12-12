# Aurora Design Tokens (`DESIGN_TOKENS.md`)

> **Theme Switcher Modes:** <kbd>Light</kbd> · <kbd>Dark</kbd> · <kbd>Aurora</kbd> · <kbd>Neon Kowloon</kbd> · <kbd>Auto</kbd> *(Default)*

---

## 1. Smart Theme Logic (`Auto` vs. Manual)

| Mode                 | Standard Pages (`/` `/shop` `/cart`) | Aurora Series (`/collections/aurora`) | Persistence                     |
| :------------------- | :----------------------------------- | :------------------------------------ | :------------------------------ |
| **`Auto` (Default)** | `Light` (Editorial Gallery)          | `Aurora` (Atmospheric Dark)           | Dynamic by route                |
| **Manual Selection** | Locked to chosen theme               | Locked to chosen theme                | `localStorage` (`aurora_theme`) |

---

## 2. Theme Color Palettes

| Semantic Token     | `Aurora` (Signature)       | `Light` (Default) | `Dark` (Midnight) | `Neon Kowloon`        |
| :----------------- | :------------------------- | :---------------- | :---------------- | :-------------------- |
| `--bg-canvas`      | `#07070B`                  | `#FAFAFA`         | `#0E0E12`         | `#070B14`             |
| `--bg-surface`     | `#111115` *(Glass `0.72`)* | `#FFFFFF`         | `#18181F`         | `#0F172A`             |
| `--bg-subtle`      | `rgba(255,255,255,0.06)`   | `#F4F4F5`         | `#22222B`         | `#1E293B`             |
| `--text-primary`   | `#FAFAFA`                  | `#09090B`         | `#F4F4F5`         | `#FFFFFF`             |
| `--text-secondary` | `#94A3B8`                  | `#64748B`         | `#71717A`         | `#94A3B8`             |
| `--border-subtle`  | `rgba(255,255,255,0.10)`   | `#E2E8F0`         | `#27272A`         | `#1E293B`             |
| `--accent-primary` | `#38BDF8` → `#F472B6`      | `#09090B`         | `#60A5FA`         | `#F43F5E` / `#22D3EE` |

<details>
<summary><strong>Aurora Atmospheric Glow & Fallback Spec (Click to expand)</strong></summary>

* **Glass Surface**: `background: rgba(17, 17, 22, 0.72); backdrop-filter: blur(12px);`
* **Ambient Glow Plumes**: Blurred radial gradients (`#38BDF8`, `#818CF8`, `#F472B6` at `15%–22%` opacity, `blur(80px)`).
* **Fallback**: Automatically degrades to solid `#111115` + `1px` gradient rim when `backdrop-filter` is unsupported or `prefers-reduced-motion: reduce` is enabled.

</details>

<details>
<summary><strong>Status & Inventory Tokens (Click to expand)</strong></summary>

| Token              | Hex       | Usage                           |
| :----------------- | :-------- | :------------------------------ |
| `--status-success` | `#10B981` | In Stock / Order Confirmed      |
| `--status-warning` | `#F59E0B` | Low Stock (e.g., `Only 2 left`) |
| `--status-danger`  | `#EF4444` | Sold Out / Form Error           |

</details>

---

## 3. Typography & Spacing

* **English Stack**: `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`
* **Traditional Chinese**: `"PingFang TC", "Noto Sans TC", sans-serif`
* **Weight & Rhythm**: `200–300` (Thin/Light) default · Fixed `letter-spacing: 0.08em` · `tabular-nums` on all prices and stock counts.

| Token            | Size   | Weight | Tracking | Role                     |
| :--------------- | :----- | :----- | :------- | :----------------------- |
| `--text-hero`    | `36px` | `200`  | `0.12em` | Hero & collection titles |
| `--text-h2`      | `24px` | `300`  | `0.10em` | Section headers          |
| `--text-h3`      | `18px` | `300`  | `0.08em` | Product titles & drawers |
| `--text-body`    | `15px` | `300`  | `0.08em` | Body copy, buttons, nav  |
| `--text-caption` | `12px` | `400`  | `0.08em` | Badges, prices, metadata |

---

## 4. Radii & Motion

* **Radii**: `6px` (`--radius-sm` inputs/pills) · `12px` (`--radius-md` cards/buttons) · `16px` (`--radius-lg` banners/drawers) · `9999px` (`--radius-full` badges)
* **Transitions**: `180ms cubic-bezier(0.16, 1, 0.3, 1)` hover · `250ms ease` theme switch