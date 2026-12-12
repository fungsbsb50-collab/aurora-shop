# Aurora Design Tokens (`DESIGN_TOKENS.md`)

> **Theme Switcher Modes:** <kbd>Light</kbd> · <kbd>Dark</kbd> · <kbd>Aurora</kbd> · <kbd>Neon Kowloon</kbd> · <kbd>Auto</kbd> *(Default)*  
> **Implementation:** Centralized in `lib/theme.ts` using static TailwindCSS utility class strings (no traditional CSS variable stylesheets).

---

## 1. Smart Theme Logic (`Auto` vs. Manual)

| Mode                 | Standard Pages (`/` `/shop` `/cart`) | Aurora Series (`/collections/aurora`) | Persistence                     |
| :------------------- | :----------------------------------- | :------------------------------------ | :------------------------------ |
| **`Auto` (Default)** | `Light` (Editorial Gallery)          | `Aurora` (Atmospheric Dark)           | Dynamic by route                |
| **Manual Selection** | Locked to chosen theme               | Locked to chosen theme                | `localStorage` (`aurora_theme`) |

---

## 2. Theme Token Map (`lib/theme.ts`)

All components read static Tailwind classes from `THEMES[activeTheme]`:

| Key (`THEMES[t].*`) | `aurora` (Signature)                                                                       | `light` (Default)                      | `dark` (Midnight)                      | `neon` (Neon Kowloon)                  |
| :------------------ | :----------------------------------------------------------------------------------------- | :------------------------------------- | :------------------------------------- | :------------------------------------- |
| `canvas`            | `bg-[#07070B] text-[#FAFAFA]`                                                              | `bg-[#FAFAFA] text-[#09090B]`          | `bg-[#0E0E12] text-[#F4F4F5]`          | `bg-[#070B14] text-white`              |
| `surface`           | `bg-[#111115]/75 backdrop-blur-md border border-white/10`                                  | `bg-white border border-[#E2E8F0]`     | `bg-[#18181F] border border-[#27272A]` | `bg-[#0F172A] border border-[#1E293B]` |
| `subtle`            | `bg-white/[0.06] border border-white/10`                                                   | `bg-[#F4F4F5] border border-[#E2E8F0]` | `bg-[#22222B] border border-[#27272A]` | `bg-[#1E293B] border border-[#1E293B]` |
| `textPrimary`       | `text-[#FAFAFA]`                                                                           | `text-[#09090B]`                       | `text-[#F4F4F5]`                       | `text-white`                           |
| `textSecondary`     | `text-[#94A3B8]`                                                                           | `text-[#64748B]`                       | `text-[#71717A]`                       | `text-[#94A3B8]`                       |
| `accentBg`          | `bg-gradient-to-r from-[#38BDF8] via-[#818CF8] to-[#F472B6] text-[#07070B]`                | `bg-[#09090B] text-white`              | `bg-[#60A5FA] text-[#0E0E12]`          | `bg-[#22D3EE] text-[#070B14]`          |
| `accentText`        | `bg-gradient-to-r from-[#38BDF8] via-[#818CF8] to-[#F472B6] bg-clip-text text-transparent` | `text-[#09090B]`                       | `text-[#60A5FA]`                       | `text-[#F43F5E]`                       |

> **Tailwind Rule:** Always store complete static class strings in `lib/theme.ts` (never dynamic interpolation like `` `bg-[${hex}]` ``) so Tailwind's compiler generates every class.

<details>
<summary><strong>Status & Inventory Classes (Click to expand)</strong></summary>

| State       | Tailwind Classes                      | Usage                           |
| :---------- | :------------------------------------ | :------------------------------ |
| **Success** | `text-[#10B981]` / `border-[#10B981]` | In Stock / Order Confirmed      |
| **Warning** | `text-[#F59E0B]` / `border-[#F59E0B]` | Low Stock (e.g., `Only 2 left`) |
| **Danger**  | `text-[#EF4444]` / `border-[#EF4444]` | Sold Out / Form Error           |

</details>

---

## 3. Typography & Spacing

- **English Stack**: `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`
- **Traditional Chinese**: `"PingFang TC", "Noto Sans TC", sans-serif`
- **Weight & Rhythm**: `font-extralight` / `font-light` (`200–300`) default · Fixed `tracking-[0.08em]` · `tabular-nums` on all prices and stock counts.

| Role               | Tailwind Classes                             | Usage                    |
| :----------------- | :------------------------------------------- | :----------------------- |
| **Hero**           | `text-4xl font-extralight tracking-[0.12em]` | Hero & collection titles |
| **Section (`h2`)** | `text-2xl font-light tracking-[0.10em]`      | Section headers          |
| **Card (`h3`)**    | `text-lg font-light tracking-[0.08em]`       | Product titles & drawers |
| **Body**           | `text-[15px] font-light tracking-[0.08em]`   | Body copy, buttons, nav  |
| **Caption**        | `text-xs font-normal tracking-[0.08em]`      | Badges, prices, metadata |

---

## 4. Radii & Motion

- **Radii**: `rounded-md` (inputs/pills) · `rounded-xl` (cards/buttons) · `rounded-2xl` (banners/drawers) · `rounded-full` (badges)
- **Transitions**: `transition duration-200 ease-out` (hover/focus) · `transition-colors duration-300` (theme switch)
