# QuadPulse — 2027 Habit, AI Arsenal & Life Improvement App

A local-first, installable PWA (Progressive Web App) with a **Fluid Liquid Glass UI** (Light & Dark mode) designed to track your year across **4 weighted pillars**: **Mind (20%)**, **Body (20%)**, **Career (50%)**, and **AI Arsenal (10%)**.

## Features
- **Daily Check-in & Pulse Bar**: Tap daily habits, unlock Green Days (5+ habits), build Green Streaks, and earn 8 Mastery Badges.
- **Interactive Month Grid & Year Overview**: 31-day dot matrix with proportional Week 5 scaling, Chart.js Daily Pulse & 12-Month Trend charts, and downloadable PNG Score Cards.
- **Daily Journal Note**: Mood tags, daily reflections, and searchable past-entry history stored privately in `localStorage`.
- **Monetizable AI Arsenal**: Persona-filtered daily AI tool directory with uses, advantages, affiliate URLs, promo codes, and Featured Partner slots.
- **Life Improvement Growth Hub**: Indian & Global books, podcasts, and creators with AI-guided daily spotlight recommendations tailored to your weakest pillar.
- **Automated Daily Updates**: Powered by GitHub Actions + Gemini API updating `ai-tools.json` and `growth-picks.json` every morning at 6:00 AM IST.

## Quick Deploy (Free on Vercel / Cloudflare Pages)
1. Upload all files in this folder to a new GitHub repository (`quadpulse`).
2. Connect the repository to [Vercel](https://vercel.com) or [Cloudflare Pages](https://pages.cloudflare.com) — zero build command needed (static site).
3. *(Optional for daily auto-refresh)* Go to GitHub **Settings → Secrets and variables → Actions → New repository secret**, add `GEMINI_API_KEY` (free key from Google AI Studio), and enable Actions.
4. Edit `ai-tools.json` and `growth-picks.json` anytime to insert your own Amazon / SaaS affiliate links and sponsored partner tools.
