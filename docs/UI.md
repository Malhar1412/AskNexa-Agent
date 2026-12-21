# Screen audit and navigation

Paths below are relative to the original Stitch screens folder outside Git. The linked shared stylesheet was absent from the export. The scripts simulate outcomes locally. They provide no authentication, indexing, delivery or measurement.

| Reference | Interactions to preserve | Required changes |
|---|---|---|
| landing-page/AskNexaLanding.html | Mobile drawer, section anchors, FAQ accordion, Harborview demo prompts and sample file, platform tabs, copy snippet, monthly/annual toggle | Keep a clearly labeled fixture demo isolated from real data. Route free CTAs through registration. Defer pricing toggle and plan selection until commercial terms exist. |
| auth-register/CompanyRegistration.html | Full name, company, work email, password and visibility toggle | Replace direct setup link with validated submission and email verification. Provide field errors, pending state and retry. |
| auth-login/CompanyLogin.html | Password visibility, keep signed in, recovery form, registration modal, Google and Microsoft buttons | Use one registration route to avoid duplicate forms. Add reset completion, expired link, resend and logout. Hide social buttons until supported. |
| onboarding-wizard/OnboardingWizard.html | Stepper, back, continue, save and exit, sample FAQ, preview, test, copy and activation | Save drafts on server, show indexing progress and calculate readiness from saved state. Remove prefilled demo sources from real accounts. |
| company-dashboard/CompanyDashboard.html | Responsive sidebar, 7/30/90-day ranges, status toggle, checklist, quick actions, charts, usage and filtered recent conversations | Replace placeholder links and toast-only actions. Show live counts, empty states, real delivery errors and links to transcripts. Hide bot switcher with one bot. |

## Route map and missing views

- Public routes are /, /register, /verify-email, /login, /forgot-password and /reset-password. Add /privacy, /terms and support contact before pilot. Successful login resumes unfinished setup or opens /app. Unauthenticated deep links return through login with validated internal destinations only.
- /setup/1 through /setup/7 reuse the editor components below. Save & exit opens /app with a resume checklist. Draft owners can reach management pages even before publishing. Failed saves keep local edits and allow retry.
- /app is the dashboard. Upload opens /app/knowledge with its file picker. Add list, detail, extraction preview, processing progress, publish permission, retry and confirmed removal. Use /app/customize for style and greeting, /app/playground for private questions and source inspection and /app/integration for approved origin, snippet, install check and pause/reactivate.
- /app/conversations supports outcome filters and pagination. /app/conversations/:id shows the thread, citations and feedback. /app/analytics expands the dashboard by date and unanswered questions. /app/settings edits profile, handoff address and account preferences. Billing and member screens come later.
- /widget/:publicKey is the missing visitor experience. Provide launcher, greeting, question input, waiting state, answer, citation drawer, helpful/unhelpful controls, new conversation and contact link. Explain unavailable, offline and quota states. Keep visitor history separate from admin sessions.
- Add accessible labels, visible focus, keyboard dismissal and focus return, readable color contrast, mobile layouts, announced progress, disabled pending actions and recoverable empty, expired-session, forbidden and missing-page states.

## Setup gates

1. Save a display name, one of three reply styles and a greeting.
2. Validate company name, category, website and support email. Confirm which contact will be public.
3. Upload PDF, DOCX or TXT. Poll until indexed. Preview extracted material and explicitly approve visitor-safe sources. CSV, website import and auto-sync are future work.
4. Preview accent color and left/right placement. Reject unreadable combinations.
5. Run a cited test against the approved sources. Require the owner to inspect the passage. Repeat after knowledge changes.
6. Register the exact site origin and show one canonical snippet using data-bot-id. The landing and dashboard examples use data-bot instead. Generate all copies from the same component. Copying cannot prove installation. Show a separate last-seen signal.
7. Recheck verification, profile, styling, approved indexed content, current successful test and origin on the server. Confirm publication explicitly. Activation can precede installation. Show “enabled” separately from “seen on site”.

## Honest metrics

Count visitor conversations by first accepted question in a UTC window, compare equal preceding windows and show raw counts when the prior value is zero. Classify by latest completed reply as cited, contact offered or error. Show pending separately. A cited reply does not prove resolution. A contact link does not prove email delivery. Track visitor questions separately from conversation count, average successful response latency and current ready source count. Exclude playground and demo traffic. Show daily totals for the selected range and label partial days.
