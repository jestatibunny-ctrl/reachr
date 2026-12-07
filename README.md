# reachr

A cold-emailing tool that ranks Indian startup founders by what you have in common with them, drafts a short professional email for each one, and tracks your outreach.

Built for the Proofr Full-Stack Tech Internship assignment. The reference tool was Mapped (investment banking). reachr is for **startups in India**.

**Live demo:** https://jestatibunny-ctrl.github.io/reachr/ (works once GitHub Pages is turned on for this repo)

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

The list is a hand-picked set of 27 Indian startups I would want to work at, from large known names (Razorpay, Zerodha, Postman) to newer ones (Appsmith, Jar, FamPay, Sarvam AI, Ultrahuman). It includes fintech, developer tools, SaaS, hardware and consumer companies.

- **Verification status (checked 7 December 2026):** Five rows were checked against live public sources and carry a source link in the code: Jar, FamPay (FamApp), Rapido, Appsmith and Ather Energy. Two corrections came from this check: FamPay's CEO is Sambhav Jain (not Kush Taneja, who is reported to be leaving) and its site is famapp.in, and Appsmith is headquartered in San Francisco with engineering in Bengaluru. The other 22 rows are **not yet verified** and show that in the founder profile card.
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

A browser cannot open raw mail connections, so this runs as a separate script, `verify_emails.py`, which never sends an email:

```bash
pip install dnspython
python verify_emails.py founders_sample.csv --mx-only   # DNS check only (safe)
python verify_emails.py founders_sample.csv             # also asks each mail server about each address
```

Port 25 is blocked on many networks, so the SMTP step may report "unknown". The results go to `results.csv`. I have not run this against live servers yet, so the sample results table in the methodology doc needs to be filled from your own run.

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

- Database of 27 startups, mostly well-known. Founder names, roles and domains were written from public knowledge and have not been checked against live sources.
- Email verification is a separate script (`verify_emails.py`) and is not part of the web page.
- Scanned (image-only) PDFs have no text to read. Paste the text instead.
- Matching is keyword overlap, not semantic search.
- The pipeline is stored in one browser and is not synced.
- Test send uses a `mailto:` link, so it depends on a mail app being set up on your device.

## Notes

- No API keys or secrets are in this repository.
- Not affiliated with Mapped. Built as a demo for a hiring assignment.
- Respect the terms of any site you use when sourcing data.

## Logo

The R logo is an original mark drawn as inline SVG in `index.html`. It is also used as the browser-tab icon.

## Details check

Step 1 will not continue until your name, a valid email, your resume text, where you grew up, where you studied and your interests are all filled in. Missing fields turn red and a warning lists them.
