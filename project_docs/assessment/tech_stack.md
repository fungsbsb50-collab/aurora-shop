# Aurora Project - Tech Stack

## 1. Frontend

- **Tech**: Next.js (React) + Tailwind CSS
- **Purpose**: Build a fast, modern, and responsive user interface.
- **Expectation**:
  - Server-side rendering (SSR) for fast page loads.
  - Tailwind v4 for rapid, utility-first styling.
  - Component-based architecture for reusable UI (e.g., product cards).

## 2. Backend & Business Logic

- **Tech**: Python (FastAPI) + Supabase (SQL Functions)
- **Purpose**: Layer the business logic to ensure both security and high performance.
- **Expectation**:
  - **Python (API Gateway)**: Handles incoming requests, routes data, and manages complex integrations (like third-party payments or emails).
  - **Supabase (Database Layer)**: Utilizes underlying PostgreSQL to create **SQL Functions**. Sensitive core operations (e.g., inventory deduction, preventing overselling, transactions) are executed directly at the database level to guarantee atomicity and data consistency.

## 3. Database

- **Tech**: Supabase (Cloud PostgreSQL)
- **Purpose**: Store persistent data (clothing items, users, orders) securely in the cloud.
- **Expectation**:
  - **24/7 Availability**: No longer tied to the local computer's localhost.
  - Real-time capabilities (if needed later).
  - Built-in dashboard to easily view and manage data.

## 4. Architecture & Data Flow

- **Pattern**: Decoupled (Frontend + Backend + Cloud DB)
- **Flow**: `Next.js` (Client) ➡️ `FastAPI` (Server) ➡️ `Supabase` (Database)
- **Why this way?**:
  - Separates concerns (UI vs. Logic vs. Data).
  - The backend acts as a secure gateway, preventing direct public access to the database core.

## 5. Development Tools

- **Version Control**: Git & GitHub (Monorepo structure: `/front_end` and `/back_end`)
- **API Testing**: FastAPI Swagger UI (auto-generated `/docs`)
