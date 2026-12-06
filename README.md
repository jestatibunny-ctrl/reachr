# reachr

A cold-emailing tool that ranks Indian startup founders by what you have in common with them, drafts a short professional email for each one, and tracks your outreach.

Built for the Proofr Full-Stack Tech Internship assignment. The reference tool was Mapped (investment banking). reachr is for **startups in India**.

**Address:** reachr.com (custom domain, see below)

**Live demo:** [reachr.com](https://reachr.com/)

## How it works

1. **Add your background:** Upload a PDF or text resume, or paste it. Add where you grew up, where you studied, and what you do outside classes. reachr shows the facts it read.
2. **Find the right founders:** A ranked table with rank, founder, role, startup, location and the connection you share.
3. **Review and send:** A short email is drafted for each person. You edit the subject and body, check the founder profile, and send a **test email to yourself**.
4. **Track outreach:** A pipeline with a status for each person (Drafted, Test sent, Sent, Replied, Call booked).

reachr never emails founders. The test send opens your own mail app with the draft addressed to **your** email.

## Run it

It is one file with no build step.

1. Clone the repo.
2. Open `index.html` in a browser.

An internet connection is needed to load the font and the PDF library.

## Publish it on GitHub Pages

1. Push `index.html` and this README to a GitHub repo.
2. Go to the repo's **Settings > Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, pick `main` and `/ (root)`, then save.
4. After a minute your site is live at `https://<your-username>.github.io/<repo-name>/`.

## Where data is stored

| Data | Where it lives |
| --- | --- |
| Your resume and answers | In the page while you use it. Not uploaded anywhere. |
| PDF reading | In your browser, using pdf.js. |
| Pipeline (statuses) | Your browser's `localStorage`, on your device only. |
| Startup list | Hard-coded in `index.html` (the `startups` array). |

There is **no server, no database and no API key**. Clearing your browser data clears the pipeline, and it is not shared between devices.

## The startup database

The list is a hand-picked starter set of 15 Indian startups I would want to work at: Razorpay, Zerodha, CRED, Postman, Groww, Meesho, Zepto, Freshworks, Darwinbox, Hasura, Juspay, Cashfree Payments, Chargebee, BrowserStack and Sarvam AI.

- **Sourcing:** Founder names, roles, cities and founding years were written from public knowledge, not scraped. They have **not** been checked against live sources, so verify each row before relying on it.
- **Colleges:** Filled in only where widely published. Empty means unknown.
- **Emails:** **No email addresses are stored and none have been verified.** The page shows guessed patterns (`first@`, `first.last@`, `flast@`), labelled as guesses.

To add a startup, add an object to the `startups` array:

```js
{ company: "Name", founder: "Founder Name", role: "Co-founder and CEO", city: "Bengaluru",
  sector: "Fintech", founded: 2015, domain: "company.com", college: "",
  tags: ["fintech", "api"], about: "what the company does" }
```

Tags should come from the `vocabulary` list so they can match a resume.

## How matching works

- The resume and interests are checked against a vocabulary (for example java, sql, api, fintech, hiring). Related words map together, so "spring" counts as "backend".
- Score = 25 + 17 per shared tag + 12 for the same city + 25 for the same college, capped at 98.
- The Connection column shows the strongest link: same college, then a shared tag, then the same city.

## How emails stay true

Every sentence is built from a fact found in your resume or answers: your degree, your college, a shared interest, or a shared city. If there is no overlap, the email says only that you follow the company's work. There is no invented praise or fake detail. You should still read and edit each draft.

## Finding and verifying founder emails (not built)

1. **Find:** Check public sources first (company contact or press pages, speaker pages, public GitHub commits). If none, find one confirmed company email to learn the pattern.
2. **Guess:** Try `first@`, `first.last@`, `flast@`, `firstl@`.
3. **Verify without sending:** Check the syntax, look up the domain's MX records, run an SMTP `RCPT TO` check, and test a random fake address to spot catch-all domains.
4. **Label:** Valid, invalid, catch-all (risky) or unknown. Drop invalid ones.

A browser cannot open raw mail connections, so this would run as a small script or backend job.

**Cost per 1,000 founders (estimates, check current pricing):**

| Approach | Cost |
| --- | --- |
| Free, DIY (public sources plus own MX and SMTP checks) | About ₹0 in money, but roughly 10 to 15 hours of work |
| Paid verification API | About $15 to $40 |
| Paid finder plus verifier | About $50 to $150 |

Expect to verify only about 60 to 70% of founders either way.

## Libraries

| Library | Use | Loaded from |
| --- | --- | --- |
| pdf.js 3.11.174 | Read text from PDF resumes in the browser | cdnjs |
| Plus Jakarta Sans | Font | Google Fonts |

## Limitations

- Small database of 15 well-known startups, not a large or early-stage list. Data has not been verified against live sources.
- No email finding or verification is built.
- Scanned (image-only) PDFs have no text to read. Paste the text instead.
- Matching is keyword overlap, not semantic search.
- The pipeline is stored in one browser and is not synced.
- Test send uses a `mailto:` link, so it depends on a mail app being set up on your device.

## Notes

- No API keys or secrets are in this repository.
- Not affiliated with Mapped. Built as a demo for a hiring assignment.
- Respect the terms of any site you use when sourcing data.

## Using the reachr.com address

The page shows reachr.com as its name, but the domain only works once you own it and point it at your host. For GitHub Pages: buy the domain, add it under **Settings > Pages > Custom domain**, and add the DNS records GitHub lists for your registrar. This repository includes a `CNAME` file containing `reachr.com`.

## Logo

The R logo is an original mark drawn as inline SVG in `index.html`. It is also used as the browser-tab icon.
