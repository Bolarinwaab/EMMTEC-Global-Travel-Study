# EMMTEC Global Travel & Study — Production Readiness Plan

Status: pre-publication review. No production payment, supplier booking, domain change or deployment is enabled.

## 1. What is implemented in this review branch

- Responsive static website pages for Home, About, Study Abroad, Travel Services, Services, Contact, Privacy and 404.
- Curated study opportunity and official travel/visa resource links.
- Travel enquiry form with route, dates, traveller count and a preferred quotation currency (NGN, USD or GBP).
- Enquiry forms prepare email for the visitor to review and send. They do not submit to a server.
- Booking-platform architecture document covering customer accounts, flight/hotel supplier APIs, payment lifecycle, staff console, ledger, audit and security.
- The preferred currency field is explicitly not a payment control. No live inventory, confirmed reservation, ticket, hotel order, payment or refund is performed by the current static site.

## 2. Currency acceptance and settlement matrix

| Currency | EMMTEC corporate account | Current implementation status |
|---|---|---|
| NGN | Confirmed by EMMTEC | Default intended checkout currency after merchant approval |
| USD | Confirmed by EMMTEC | Enable only after payment-provider and bank-account verification |
| GBP | Confirmed by EMMTEC | Quote preference only until provider confirms GBP checkout and direct GBP settlement |
| SAR / other | Not confirmed as settlement accounts | Indicative conversion only unless separately approved |

Important: a domiciliary account does not automatically mean a payment gateway can settle that currency to it. Confirm customer charge currency, cardholder conversion, processor balance currency, payout currency, beneficiary bank and payout fees separately.

Paystack's current public documentation lists NGN and USD for Nigerian merchants. Its USD payout instructions require a Zenith Bank USD domiciliary account and successful provider verification. GBP is not listed for Nigerian merchants in its supported-currency table. Therefore do not configure GBP checkout on Paystack unless Paystack gives EMMTEC written approval for the exact route. Evaluate Flutterwave or another appropriately regulated provider for GBP only after written confirmation of direct GBP settlement to EMMTEC's corporate GBP account.

Official references:
- https://paystack.com/docs/v2/api/supported-currencies
- https://support.paystack.com/en/articles/2130690
- https://support.paystack.com/en/articles/2125314
- https://flutterwave.com/

## 3. Business onboarding actions

### Paystack
1. EMMTEC's authorised company representative opens the official Paystack business onboarding page: https://paystack.com/.
2. Complete business/KYB verification using the registered legal company details and corporate documents.
3. Request international payments and provide the required business information.
4. Add the NGN corporate payout account inside the secure merchant dashboard.
5. Add the USD domiciliary account inside the secure dashboard and complete Paystack's verification. Do not send account numbers or documents through GitHub or chat.
6. Ask Paystack support to confirm in writing whether GBP checkout and direct GBP payout to EMMTEC's GBP corporate account are supported for this Nigerian merchant.
7. Save provider approval evidence and exact fee, refund, chargeback, payout and currency-conversion terms for finance review.

### GBP alternative
If Paystack cannot approve GBP, request a written proposal from Flutterwave and at least one other regulated provider. Flutterwave's public payment-method table lists GBP for the United Kingdom, and its payout documentation lists GBP transfers to UK bank accounts; this does not establish that a Nigeria-registered merchant can collect GBP and settle directly to a GBP domiciliary account held at Zenith Nigeria. Obtain written confirmation for EMMTEC's exact legal entity and beneficiary account before choosing it. Confirm:
- Nigerian company eligibility and merchant-of-record arrangement.
- GBP card acceptance and GBP-denominated checkout.
- Direct GBP payout specifically to the nominated EMMTEC GBP corporate domiciliary account at Zenith Nigeria (not a UK beneficiary account and not automatic conversion to NGN or USD).
- Minimum payout, fees, FX spread, reserves, settlement cycle, chargebacks and refunds.
- Whether flight/travel merchant category and supplier payments are permitted.

## 4. Travel supplier onboarding

### Flights
Apply to Duffel and confirm contract approval, ticketing authority, target-market coverage, markup rules, payment sequencing, booking support, changes, cancellations and refund responsibility. Obtain sandbox credentials through the supplier's official dashboard. Do not scrape consumer flight sites or describe outbound comparison links as EMMTEC bookings.

Official references:
- https://duffel.com/flights
- https://duffel.com/docs/guides/getting-started-with-flights

### Hotels
Select an approved hotel wholesaler/aggregator after reviewing inventory coverage, taxes, cancellation policies, payment terms, customer service, refunds and contract obligations. Do not advertise live hotel reservations until the integration can create and confirm supplier orders.

## 5. Technical work still required

The current repository is a static HTML website. A production booking engine still requires:
- Dynamic application and API service.
- PostgreSQL database and schema migrations.
- Customer registration, authentication, account recovery and staff roles.
- Live flight and hotel search, price revalidation and supplier order management.
- Hosted payment checkout, signed webhook verification, idempotency and refunds.
- Customer booking history and staff administration console.
- Secure private document storage if required, with access controls and retention rules.
- Transactional email, operational alerts, audit log and settlement reconciliation.
- Staging environment, automated tests, security review and backups.

No payment secret, supplier API key, bank account number, passport data or card information belongs in Git.

## 6. Acceptance tests before production

- All website pages render at desktop and mobile widths.
- All internal navigation, outbound official links and form validation work.
- Enquiry forms produce correct structured email content and disclose that the user must send it.
- NGN/USD/GBP quotation preference is captured but never represented as a live payment option.
- Flight offers are repriced before checkout.
- Payment success is confirmed server-to-server; browser redirects alone cannot mark a payment successful.
- Duplicate webhooks and repeated booking requests do not create duplicate charges or supplier orders.
- Supplier booking failure after payment enters an exception queue and tested refund process.
- Refunds, chargebacks and settlement reports reconcile with the internal ledger.
- Staff access is role-restricted and auditable.
- Privacy notice, terms, cancellation/refund policies and required regulatory disclosures are reviewed.
- Production credentials, domain/DNS and live charges are enabled only after owner approval.

## 7. Owner-controlled release gates

The owner must explicitly approve each of the following:
1. Payment provider and written NGN/USD/GBP settlement terms.
2. Flight and hotel supplier contracts and ticketing/fulfilment model.
3. Final fees, markups, customer terms, refund policy and privacy documentation.
4. Production deployment, custom-domain DNS changes and live payment activation.

Until then, keep this branch in review and keep live transactions disabled.
