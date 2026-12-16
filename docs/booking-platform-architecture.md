# EMMTEC Global Travel — Booking Platform Architecture

Status: Proposed architecture / pre-publication review
Branch: pre-publish-review
Production payments and supplier booking: NOT enabled

## 1. Product scope

Build a Wakanow-style booking experience under EMMTEC Global Travel & Study:
- Flight search: one-way, return and multi-city; passenger/cabin selection; live supplier offers; baggage and fare rules; reprice before checkout; booking, ticket/order status, cancellation/change requests.
- Hotels: destination, check-in/check-out, rooms and guests; live property/rate search; cancellation policy; revalidation; booking confirmation and support.
- Visa assistance: enquiry and case-management workflow only. Do not imply that EMMTEC issues visas or can guarantee approvals.
- Customer account: profile, travellers, bookings, payment receipts, support cases and status notifications.
- Staff console: search bookings, verify payment, supplier order references, issue/refund status, customer support, reconciliation and audit history.

## 2. Recommended stack

- Frontend: Next.js + TypeScript, responsive mobile-first UI, deployed only after approval.
- Backend: TypeScript service/API (Next.js server routes or a separate Node service).
- Database: PostgreSQL (Neon or Supabase are viable managed options); use migrations and backups.
- Authentication: managed authentication with email verification, password reset and optional MFA for staff.
- Background jobs: queue for payment webhooks, supplier booking, ticketing status, emails, retries and reconciliation.
- Email: transactional email provider; WhatsApp integration only after business account approval.
- Observability: structured logs, error tracking, audit events, alerts and daily reconciliation reports.

The current static site remains a public marketing and discovery frontend until the dynamic application is built and tested.

## 3. Supplier integrations

### Flights — shortlist Duffel first
Duffel offers flight search, offer repricing, order creation, order management and ancillary services. Its onboarding, commercial approval, market coverage, payment model and ticketing authority must be confirmed with Duffel before production use.
Official references:
- https://duffel.com/flights
- https://duffel.com/flights/book
- https://duffel.com/docs/guides/getting-started-with-flights

Implementation flow:
1. Create offer request with route, dates, passenger types and cabin.
2. Display returned live offers with airline, itinerary, baggage, fare conditions and currency.
3. Re-fetch/reprice selected offer immediately before checkout because offers can expire/change.
4. Create an internal pending booking and payment intent.
5. Collect payment through approved gateway.
6. After verified payment, create supplier order using the supplier's supported payment/accreditation model.
7. Persist supplier order ID and booking reference; poll/webhook for final ticket/order status.
8. If supplier booking fails after customer payment, automatically initiate a refund/void where possible and alert staff; never mark ticketed until supplier confirms.

Duffel's documented flow notes that selected offers should be refreshed before booking and that payment/booking sequencing depends on the chosen supplier payment method. Do not assume every Duffel account supports direct customer-card collection or the same ticketing model.

### Hotels
Evaluate Duffel Stays and at least one alternative hotel wholesaler/aggregator. Confirm written access to live inventory, refundable/non-refundable rate handling, taxes, payment terms, cancellations, geographic coverage, customer support and settlement before choosing a provider.
Do not scrape consumer hotel websites or present affiliate search links as EMMTEC-confirmed reservations.

## 4. Payment design

### First provider: Paystack
- Register EMMTEC Systems International as a business merchant.
- Complete KYB/KYC and verify legal company name, corporate Zenith account ownership and authorised signatory details.
- Request international payment activation.
- Begin with NGN settlement to the approved corporate account.
- Enable USD checkout/settlement only if Paystack approves the business and EMMTEC has the required Zenith USD domiciliary account.
- Treat GBP, SAR and other currency display as indicative FX conversion unless the gateway explicitly approves those checkout/settlement currencies.
- Keep secret keys and webhook secrets in server-side environment variables only.

Official references:
- https://paystack.com/
- https://paystack.com/docs/
- https://support.paystack.com/en/articles/2130690

### Checkout lifecycle
1. Backend calculates supplier price, EMMTEC markup/service fee, taxes and gateway fee policy.
2. Backend creates immutable quote with currency, expiry and price breakdown.
3. Backend creates a unique payment reference and initialises hosted checkout.
4. Customer completes payment on the gateway-hosted page.
5. Backend verifies payment server-to-server and validates amount, currency, reference and successful status.
6. Signed webhook is idempotently processed; never trust browser redirect alone.
7. Only after confirmed payment does the system proceed to supplier order creation, according to the supplier contract.
8. Reconcile gateway settlement against internal ledger daily.

No card number, CVV, PIN or OTP is stored by EMMTEC. Never expose secret API keys in browser JavaScript or Git.

### Failure and refund controls
- Use idempotency keys and unique booking/payment references.
- Handle pending, failed, abandoned, duplicate and delayed webhooks.
- If payment succeeds but supplier confirmation fails, flag booking as payment_received_supplier_failed, stop duplicate booking attempts, alert staff and initiate the approved refund path.
- Refunds must be traceable to original payment and approved by authorised staff.
- Maintain a ledger of gross amount, gateway fee, supplier cost, EMMTEC margin, refund and net settlement.

## 5. Multi-currency approach

EMMTEC has confirmed corporate settlement accounts in NGN, USD and GBP. The account numbers are deliberately excluded from this repository and must be entered only in a verified payment provider dashboard.

- NGN: intended default checkout and settlement currency, subject to merchant approval.
- USD: EMMTEC has a USD domiciliary account. Paystack's current Nigeria documentation supports NGN and USD payments and requires a Zenith USD domiciliary account for USD payouts; merchant and account verification remain mandatory.
- GBP: EMMTEC has a GBP domiciliary account, but Paystack's current Nigerian currency table does not list GBP. GBP must remain a quote/display currency until a provider confirms GBP acceptance and direct GBP settlement to EMMTEC's nominated corporate account in writing.
- SAR and other currencies: display indicative conversions only unless a provider approves both checkout and settlement routes.
- Keep checkout currency, cardholder billing currency and bank settlement currency distinct in all customer disclosures.
- Store every transaction in ISO currency code and decimal-safe minor units; never use floating-point arithmetic for money.
- Show exchange-rate source and timestamp, and lock the quote for a short disclosed period.
- Do not silently convert a customer's payment currency.

## 6. Core data model

- users, customer_profiles, staff_users, roles
- traveller_profiles
- flight_searches, flight_offers, hotel_searches, hotel_offers
- quotes, bookings, booking_passengers, booking_segments, hotel_guests
- payments, payment_events, refunds, settlement_batches, ledger_entries
- supplier_orders, supplier_events
- support_cases, visa_assistance_cases, notifications
- audit_logs, idempotency_keys

Store only information needed for the booking. Encrypt sensitive personal data at rest, restrict staff access by role, define retention/deletion rules and obtain consent for processing passport and traveller information.

## 7. Main application pages

Customer:
- /travel (search landing page)
- /flights/results
- /hotels/results
- /checkout
- /payment/status
- /my-account
- /my-bookings/[reference]
- /support
- /visa-assistance

Staff:
- /admin/dashboard
- /admin/bookings
- /admin/payments
- /admin/refunds
- /admin/suppliers
- /admin/customers
- /admin/reconciliation
- /admin/audit

## 8. Security and compliance gates

- HTTPS everywhere; secure cookies; CSRF protection; input validation and rate limiting.
- Hosted checkout; no storage/handling of card data.
- Verify gateway webhook signatures and supplier webhook authenticity.
- RBAC, MFA for staff, audit logging and least-privilege credentials.
- Encrypt passport and identity documents; private object storage; short-lived signed download links.
- Privacy notice, consent, retention schedule, incident response and data-subject request process.
- Confirm applicable Nigerian travel agency/tour operator, consumer protection, tax, data protection and payment rules with qualified advisers and relevant authorities.
- Obtain supplier contracts and clarify who is merchant of record, who issues tickets, chargeback liability, refunds and after-sales support.
- Never claim guaranteed visas, jobs, admissions, refunds or ticket issuance.

## 9. Delivery phases

### Phase 0 — business onboarding and decisions
- Register Paystack merchant account and complete company verification.
- EMMTEC has confirmed separate NGN, USD and GBP corporate settlement accounts; verify ownership and account details directly inside the merchant dashboard.
- Register Paystack and request international card acceptance; configure NGN first and request USD only after provider verification.
- Ask Paystack in writing whether GBP checkout and GBP settlement are available for this Nigerian merchant (current public supported-currency documentation lists NGN and USD for Nigeria, not GBP). If not, evaluate Flutterwave or another regulated provider for GBP acceptance and direct GBP payout to the EMMTEC GBP corporate account.
- Do not enable GBP payments based solely on the existence of a GBP bank account; obtain provider confirmation of the exact currency and settlement rail.
- Apply to Duffel and hotel supplier(s); obtain commercial terms, approval and sandbox credentials.
- Confirm EMMTEC's travel agency accreditation/partner arrangements and operational support coverage.

### Phase 1 — foundation
- Create dynamic application and PostgreSQL schema.
- Implement authentication, roles, customer profiles, staff console shell, audit trail and notification service.
- Configure staging environment and secret management.

### Phase 2 — flight search and booking sandbox
- Integrate flight offers and repricing.
- Build results, fare details, passenger form and booking states.
- Simulate payment and supplier failures; test duplicate requests, expired offers and refunds.

### Phase 3 — payment sandbox
- Integrate Paystack test mode and webhook verification.
- Test NGN and international-card scenarios; test USD only after the provider enables it for EMMTEC.
- Keep GBP checkout disabled until a provider approves GBP acceptance and direct GBP settlement to EMMTEC's GBP corporate account.
- Test settlement ledger and reconciliation for each separately approved currency.

### Phase 4 — hotels and support
- Integrate approved hotel inventory and booking workflow.
- Add cancellation/refund rules, support cases and notifications.
- Add visa assistance case management.

### Phase 5 — production readiness
- Complete security review, privacy/legal review, supplier acceptance tests and operational runbooks.
- Run end-to-end test bookings and refunds in supplier-approved test environments.
- Obtain owner approval before production credentials, live charges, DNS changes or deployment.

## 10. Launch acceptance criteria

Do not launch live booking until:
- Merchant account is approved and corporate settlement account verified.
- Supplier contracts and production credentials are active.
- Search results are live, price revalidation works and final totals are transparent.
- Payment webhook verification, idempotency and reconciliation pass tests.
- Failed supplier fulfilment after successful payment has a tested refund/exception process.
- Staff can search and manage bookings and payments with audit trails.
- Privacy, terms, cancellation and refund policies are published and reviewed.
- Owner explicitly approves production deployment.

## 11. Secrets and credentials

Never send bank login credentials, gateway secret keys, API tokens, passport scans or card details in chat or commit them to GitHub. Add secrets through the hosting provider's encrypted environment-variable settings. The public website must not display the full corporate bank account number.


## 12. Confirmed EMMTEC currency-account position (16 December 2026)

EMMTEC has confirmed that it maintains separate corporate accounts for NGN, USD and GBP. No account numbers are stored in this repository, application source, public documentation or chat-generated configuration. Finance must enter and verify the relevant account details only in the selected provider's secure merchant dashboard. The existence of a bank account does not itself establish that a payment processor supports settlement to it.
