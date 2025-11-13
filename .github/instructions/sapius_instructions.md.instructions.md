# INSTRUCTIONS.md

## 📌 Project Overview

This project is a **web platform** where users can register, log in, and interact with an **AI-powered diagnostic bot**. The system will support diagnosis and treatment workflows, user management, and reporting.

Core components include:

-   A **Django application** exposing APIs via **NinjaAPI**.
-   A **PostgreSQL database** for persistence.
-   A **frontend styled with TailwindCSS** for responsive and modern UI.
-   A **secure deployment** with HTTPS enabled (Let's Encrypt for now, production SSL later).

---

## 🛠️ Technology Stack

### Backend

-   **Framework**: Django 5.x
-   **API Layer**: Django NinjaAPI (automatic OpenAPI docs)
-   **Database**: PostgreSQL
-   **Authentication**: Django auth + JWT (via Ninja extra)
-   **ORM**: Django ORM (with Pydantic schema validation)
-   **Deployment**: Gunicorn + Nginx (containerized with Docker)

### Frontend

-   **Framework**: Django templates (HTMX or React optional for SPA extensions)
-   **Styling**: TailwindCSS (utility-first, mobile-first responsive design)
-   **Forms**: Django forms + client-side enhancements
-   **Icons**: Heroicons / Lucide

### DevOps

-   **Containerization**: Docker + Docker Compose
-   **CI/CD**: GitHub Actions (lint → test → build → deploy)
-   **Hosting**: VPS initially; AWS (EC2/ECS + RDS) for scaling
-   **SSL/TLS**: Let's Encrypt initially; Production CA for long-term

---

## 🎨 Design Methodologies

-   **Design System**:

    -   Typography: Sans-serif, accessible, scalable.
    -   Color Palette: Blue primary, neutral grays, white backgrounds, dark accents.
    -   Components: Buttons, Inputs, Modals with consistent spacing and border-radius.

-   **UX Principles**:

    -   Accessibility (WCAG 2.1 AA).
    -   Mobile-first responsive layouts.
    -   Minimal PII collection (Full Name, Email only).
    -   Clear error handling messages.

-   **API Design Principles**:

    -   RESTful, versioned (`/api/v1/...`).
    -   JSON responses only.
    -   Consistent error schema:

        ```json
        {
            "status": "error",
            "code": 400,
            "message": "Invalid request",
            "details": {}
        }
        ```

    -   Auto-generated docs via NinjaAPI.

---

## ✅ Coding Conventions

### Backend (Django + NinjaAPI)

-   Use **Pydantic models** for request/response validation.
-   Use **type hints** everywhere.
-   Follow Django’s recommended app structure (separate apps for auth, bot, reporting, etc.).
-   Write unit tests with `pytest` or Django’s test runner.

### Frontend (TailwindCSS)

-   Follow **utility-first approach** (compose classes, avoid deep nesting).
-   Ensure **responsive layouts** (use Tailwind breakpoints).
-   Keep templates clean and avoid inline styles.

### General

-   Commit style: **Conventional Commits** (`feat:`, `fix:`, `docs:`).
-   Branching: `main` (stable), `dev` (integration), feature branches (`feat/...`).
-   PRs: Must pass lint + tests before merge.

---

## 📊 Deliverables

-   **Website**: Registration, login, and bot trial page.
-   **API Endpoints**: `/diagnosis`, `/treatment`, `/reports`.
-   **Reports**: CSV export (Full Name, Email, Function Used, Timestamp).
-   **Load Testing**: Simulations for 500 → 1000 concurrent users.
-   **Docs**: Auto-generated API docs (Swagger/OpenAPI), README, Runbook.

---

## ⚡ Note for GitHub Copilot

-   Always suggest code aligned with **Django NinjaAPI + TailwindCSS + Postgres**.
-   Use **async** support where possible.
-   Generate Pydantic schemas for all request/response bodies.
-   Prefer **class-based views (Ninja routers)** over function-based.
-   Use Tailwind utility classes instead of custom CSS.
-   Default API responses must follow the structured JSON error schema above.
