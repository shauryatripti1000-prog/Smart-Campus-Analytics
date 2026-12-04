# HK27 128 — Lost & Found

Next.js 14 community lost-and-found interface. The app uses the existing Supabase tables; it does not create or migrate them.

## Setup

1. Copy `.env.example` to `.env.local` and set `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY` from your Supabase project. Never put a service-role key in the browser.
2. Install dependencies with `npm install` and run `npm run dev` (or `npm run build && npm start`).
3. Enable Supabase email authentication, configure confirmation redirect URLs for your deployment, and configure the `item-images` Storage bucket. The UI uses public image URLs. Allow authenticated users to upload only under their own `<auth.uid()>/` prefix; configure deletion and file size/type limits as appropriate.

## Security requirements

The existing database and its RLS policies are the security boundary. Before deploying, verify policies against real users: public item reads; authenticated users can insert and manage only their own items and contact rows; only an item owner or an approved claimant can read its contact row; claimants can create/read only their own claims; item owners can read claims on their items and update their status; other users cannot read claim answers. Enforce the found-item question requirement and `(item_id, claimant_id)` uniqueness in the database. The contact table must have a unique constraint on `item_id` for upsert. Ensure related records have appropriate foreign-key delete behavior. Test all policies using anon and multiple authenticated accounts, including direct API requests. The UI alone cannot enforce privacy or authorization.

Approval currently updates the claim and item in two requests, and item creation and contact creation are also separate requests (with best-effort rollback). For production-grade atomicity and concurrency control, implement transactional, authorization-checked Supabase RPCs for these operations and wire the client to them. Existing database/RLS configuration and real credentials are needed to test the end-to-end flows.
