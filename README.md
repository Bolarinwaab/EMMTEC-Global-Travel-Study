# EMMTEC Global Travel & Study

A responsive multi-page website for EMMTEC Global Travel & Study, affiliated with EMMTEC Global Services PLC.

## Website pages
- `index.html` — homepage and service navigation
- `about.html` — organisation overview and values
- `study.html` — certificates, vocational training, BSc/bachelor's, MSc/master's, PhD/doctoral and professional courses; scholarship, partial-funding and self-funded pathways; structured study enquiry
- `travel.html` — flight-ticket requests, hotel enquiries, visitor/tourist, business, family, student, transit and other visa guidance; work-visa/work-permit pathway enquiries; structured travel enquiry
- `services.html` — overview of support areas
- `contact.html` — general enquiry form and office contacts
- `privacy.html` — current static-site privacy notice
- `404.html` — not-found page

## Enquiry workflow
The travel, study and general contact forms validate required fields in the browser and prepare a structured email to `info@emmtecsystemsinternational.com.ng`. The visitor reviews and sends the email from their own email application. The static website does not store submissions or transmit them to a server. A configured email application is required. A manual email link is shown if the mail application does not open.

These forms are enquiry intake only. They do not issue tickets, reserve accommodation, submit visa or university applications, collect payments, verify job offers, or guarantee visas, admission, scholarships, employment or entry. Actual booking/payment, secure document upload, application tracking, staff CRM and live fare/hotel inventory require authorised provider integrations and a secure backend before launch.

## Local preview
From the repository folder, run:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`.

## Contact details supplied for the website
- Email: info@emmtecsystemsinternational.com.ng
- Nigeria: Bethel Street, Ikotun, Lagos — +234 903 273 3733
- Saudi Arabia: 3138 Badiah District, Riyadh — +966 534 287 419
- USA: California, USA — +1 510 239 9002

## Review branch and launch control
The `pre-publish-review` branch is a review copy, separate from `main`. No merge, hosting activation or custom-domain change should be made until the owner approves publication.

## Before launch
- Review every page and the visual identity, including replacing the vector logo artwork with the original supplied logo file if exact brand fidelity is required.
- Test all enquiry forms on desktop and mobile using an email application configured to handle mailto links.
- Confirm the exact USA office address if one is to be displayed beyond California, USA.
- Confirm service availability, provider relationships, applicable licences, fees, terms, company legal details and any required privacy/consumer disclosures.
- Add secure backend and authorised integrations only if online submissions, live flight/hotel booking, payments, document uploads or customer tracking are required.
- Verify all pages and assets, configure hosting, HTTPS and DNS only after approval.

## Important scope statement
Visa and immigration rules, admissions criteria, scholarships, employment permissions, prices and processing times are controlled by relevant governments, institutions, employers and providers and may change. Customers should verify current information with official sources. EMMTEC does not guarantee outcomes.
