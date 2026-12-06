# Aurora Project - Expected Challenges (MVP Stage)

## 1. SQL Function Design (資料庫邏輯設計)

- **The Challenge**:
  - Writing secure, atomic SQL functions in Supabase to handle stock deduction and cart updates.
  - Ensuring that two users clicking "Buy" at the exact same millisecond do not cause a "race condition" (overselling).
  - Designing JSONB structures for translations (EN/ZH) without making queries too slow.
- **Mitigation**:
  - Heavily test the SQL functions directly in the Supabase SQL Editor before connecting them to Python.
  - Use database transactions (`BEGIN ... COMMIT`) and row-level locks (`FOR UPDATE`).

## 2. Full-Stack Cooperation (前後端聯調與通訊)

- **The Challenge**:
  - Connecting Next.js to Python, and Python to Supabase smoothly.
  - Handling CORS (Cross-Origin Resource Sharing) issues again.
  - Managing Draft Orders: ensuring the frontend and backend agree on the exact cart structure and state.
  - Handling timeouts or API failures gracefully on the frontend.
- **Mitigation**:
  - Establish strict API contracts (data models) using Pydantic in FastAPI.
  - Use FastAPI's Swagger UI (`/docs`) to test every API endpoint independently before touching the frontend.

## 3. Image Generation & Asset Management (圖片處理)

- **The Challenge**:
  - We need high-quality clothing images for the MVP, but we don't have a real photoshoot.
  - Managing image uploads and storage (Supabase Storage vs. external URLs).
  - Optimizing images so the Next.js frontend loads fast.
- **Mitigation**:
  - For MVP, use AI image generators (Midjourney/DALL-E) or free stock photos (Unsplash).
  - Store image URLs in the database, use Next.js `<Image>` component for auto-optimization.

## 4. Real-time Inventory Updates (即時庫存同步)

- **The Challenge**:
  - Subscribing to Supabase Realtime channels in Next.js.
  - Ensuring the UI updates instantly when stock changes, without refreshing the page.
  - Avoiding memory leaks from open WebSocket connections.
- **Mitigation**:
  - Build a simple test component first to prove Realtime works, then integrate it into the product detail page.

## 5. Deployment & Hosting (部署與上線)

- **The Challenge**:
  - Free-tier cloud servers (Render/Railway) "spin down" (sleep) after inactivity.
  - Environment variables (API keys, DB URLs) must be configured correctly in production.
- **Mitigation**:
  - Document all `.env` variables.
  - Accept the 30-second cold start delay for the MVP, or upgrade later.
