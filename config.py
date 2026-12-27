import os

# App
APP_NAME = "BillKarma"
APP_URL = os.getenv("APP_URL", "https://billkarma.app")
# Sitemap <lastmod> for every page. Bump it when a deploy changes pages site-wide,
# so Google recrawls them. 2026-11-11: relaunch, redesign and hospital regrade.
SITE_UPDATED = "2026-11-11"
# The same, for hospital and price pages. Bump it with each release of data/published.
HOSPITAL_DATA_UPDATED = "2026-12-26"
SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
ENV = os.getenv("ENV", "development").lower()

# Database
DB_PATH = os.getenv("DB_PATH", "data/app.db")
AUTO_BOOTSTRAP_HOSPITAL_DATA = os.getenv("AUTO_BOOTSTRAP_HOSPITAL_DATA", "false").lower() == "true"
CMS_HOSPITAL_GENERAL_CSV_URL = "https://data.cms.gov/provider-data/api/1/datastore/query/xubh-q36u/0/download?format=csv"
CMS_HOSPITAL_GENERAL_CSV_PATH = "data/cms/raw/hospital_general_information.csv"

# Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = "gemini-2.5-flash"

# Analysis thresholds
# A hospital's posted surgery price under this share of Medicare's payment is a surgeon's fee or one part of the surgery.
WHOLE_PRICE_MIN_MULTIPLE = 0.75
FEE_LIST_MIN_MULTIPLE = 1.5  # when half of a hospital's surgery prices are that low, the whole list is doctors' fees
SURGERY_CODES = (10000, 69999)
MEDICARE_MARKUP_THRESHOLD = 3.0  # flag charges > 3x Medicare rate
PRICE_QUESTION_MIN_GAP = 25.0  # dollars: a $4 pill at 10x Medicare's limit isn't worth a phone call
HIGH_MARKUP_THRESHOLD = 5.0  # high severity if > 5x Medicare
HIGH_CHARGE_FLAG = 50000  # flag individual charges over $50k for review
HIGH_QUANTITY_FLAG = 3  # flag quantities > 3 for review

# Negotiation
NEGOTIATION_FEE_PERCENTAGE = 0.15
NEGOTIATION_FEE_CAP = 500.00
MAX_NEGOTIATION_ROUNDS = 5
DAYS_BETWEEN_FOLLOWUPS = 7
MAX_NEGOTIATION_DAYS = 45

# Email (for negotiation)
EMAIL_FROM_NAME = "BillKarma Patient Advocacy"
EMAIL_FROM_ADDRESS = os.getenv("EMAIL_FROM", "disputes@billkarma.app")
RESEND_API_KEY = os.getenv("RESEND_API_KEY", "")
INBOUND_WEBHOOK_SECRET = os.getenv("INBOUND_WEBHOOK_SECRET", "")

# Stripe
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
STRIPE_PRICE_REPORT = os.getenv("STRIPE_PRICE_REPORT", "")  # the report

# Slim launch: one paid product, the Bill Check Report. The scan and teaser are free; the
# per-charge findings, dispute letter and phone script unlock for REPORT_PRICE_CENTS.
# Set SLIM_LAUNCH=0 to make results free again and stop hiding the other product routes.
SLIM_LAUNCH = os.getenv("SLIM_LAUNCH", "1") == "1"
# Same price as the iOS in-app purchase (bk_report_unlock). Change both together.
REPORT_PRICE_CENTS = int(os.getenv("REPORT_PRICE_CENTS", "1999"))
REPORT_PAYMENT_PURPOSE = "bill_report"
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET", "")
STRIPE_SUCCESS_URL = os.getenv("STRIPE_SUCCESS_URL", f"{os.getenv('APP_URL', 'https://billkarma.app')}/dispute/payment-success?session_id={{CHECKOUT_SESSION_ID}}")
STRIPE_CANCEL_URL = os.getenv("STRIPE_CANCEL_URL", f"{os.getenv('APP_URL', 'https://billkarma.app')}/results/{{bill_id}}")

# Dispute flat-fee tiers (bill_total -> fee_cents)
# Under $1k: $29, $1k-$5k: $49, $5k-$20k: $99, Over $20k: $149
DISPUTE_FEE_TIERS = [
    (1000, 2900),
    (5000, 4900),
    (20000, 9900),
    (float("inf"), 14900),
]
DISPUTE_FOLLOWUP_DAYS = [7, 14, 30, 45]
# Certified mail costs several dollars a letter: send it with the initial letter and the final follow-up only.
CERTIFIED_MAIL_FOLLOWUP_NUMBERS = (len(DISPUTE_FOLLOWUP_DAYS),)
HOUSEHOLD_INCOME_MAX_USD = 5_000_000
HOUSEHOLD_SIZE_MAX = 20
DISPUTE_MAX_DAYS = 45
DAILY_JOBS_HOUR_UTC = 14  # follow-ups and reminders run once a day at this hour

# Concierge: denied-claim appeals (flat fee by amount denied)
APPEAL_PRICE_CENTS = 14900  # $149
APPEAL_PRICE_LARGE_CENTS = 29900  # $299
APPEAL_LARGE_CLAIM_THRESHOLD = 5000  # dollars denied at or above this pay the large price
# Days to file an internal appeal after the denial: 180 under ACA / ERISA rules (employer and
# individual plans), 65 for a Medicare Advantage reconsideration. Medicaid and other plans vary,
# so their deadline comes from the denial letter. Insurers decide in 30 days (pre-service),
# 60 days (post-service) or 72 hours (urgent); external review must be requested within
# 4 months of a final denial.
APPEAL_FILING_DAYS = {"employer": 180, "individual": 180, "medicare_advantage": 65}
APPEAL_DECISION_DAYS = {"pre_service": 30, "post_service": 60, "urgent": 3}
APPEAL_EXTERNAL_REVIEW_DAYS = 120
APPEAL_REMINDER_WINDOW_DAYS = 7

# Concierge: household bill plan (Stripe subscription)
HOUSEHOLD_PRICE_YEARLY_CENTS = 19900  # $199/year
HOUSEHOLD_PRICE_MONTHLY_CENTS = 2000  # $20/month
HOUSEHOLD_MATCH_TOLERANCE = 1.00  # dollars of rounding allowed between a bill and its EOB

# Concierge shared
OPS_NOTIFY_EMAIL = os.getenv("OPS_NOTIFY_EMAIL", "")
PRIVATE_UPLOAD_DIR = os.getenv("PRIVATE_UPLOAD_DIR", os.path.join(os.path.dirname(DB_PATH) or "data", "private_uploads"))

# Lob (for certified mail — debt validation letters)
LOB_API_KEY = os.getenv("LOB_API_KEY", "")
FDCPA_LETTER_PRICE_CENTS = 1900  # $19
CHARITY_CARE_APP_PRICE_CENTS = 900  # $9
SETTLEMENT_LETTER_PRICE_CENTS = 900  # $9

# Complaints to state Attorney Generals. Off until complaints.STATE_ATTORNEY_GENERAL addresses are verified.
AUTO_FILE_COMPLAINTS = os.getenv("AUTO_FILE_COMPLAINTS", "false").lower() == "true"
# Representative designations signed before this date don't authorize complaints.
COMPLAINT_AUTHORIZATION_START = "2026-11-16"

OPS_QUEUE_REPLY_LIMIT = 50
OPS_LOGIN_ATTEMPTS_PER_HOUR = 10  # per address, so the admin token cannot be guessed at speed

# Phaxio (fax sending). Twilio shut down its fax API in 2021.
PHAXIO_API_KEY = os.getenv("PHAXIO_API_KEY", "")
PHAXIO_API_SECRET = os.getenv("PHAXIO_API_SECRET", "")

# Directory monetization toggles
ENABLE_AFFILIATE_SLOTS = os.getenv("ENABLE_AFFILIATE_SLOTS", "false").lower() == "true"
ENABLE_HOSPITAL_CLAIM = os.getenv("ENABLE_HOSPITAL_CLAIM", "false").lower() == "true"
AFFILIATE_URL = os.getenv("AFFILIATE_URL", "")
CLAIM_HOSPITAL_URL = os.getenv("CLAIM_HOSPITAL_URL", "")
ENABLE_MARKUP_COMPARISONS = os.getenv("ENABLE_MARKUP_COMPARISONS", "true").lower() == "true"

# Stats cache TTL
STATS_CACHE_TTL_SECONDS = 60

# Rate limiting for /api/scan (per IP, in-memory)
RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "10"))
RATE_LIMIT_WINDOW_SECONDS = int(os.getenv("RATE_LIMIT_WINDOW_SECONDS", "3600"))
TOOLS_RATE_LIMIT_REQUESTS = int(os.getenv("TOOLS_RATE_LIMIT_REQUESTS", "60"))
TOOLS_RATE_LIMIT_WINDOW_SECONDS = int(os.getenv("TOOLS_RATE_LIMIT_WINDOW_SECONDS", "3600"))
DEBT_RATE_LIMIT_REQUESTS = int(os.getenv("DEBT_RATE_LIMIT_REQUESTS", "8"))
DEBT_RATE_LIMIT_WINDOW_SECONDS = int(os.getenv("DEBT_RATE_LIMIT_WINDOW_SECONDS", "600"))
DEBT_SEND_MAX_RETRIES = int(os.getenv("DEBT_SEND_MAX_RETRIES", "3"))
EMAIL_REPORT_RATE_LIMIT_REQUESTS = int(os.getenv("EMAIL_REPORT_RATE_LIMIT_REQUESTS", "3"))
EMAIL_REPORT_RATE_LIMIT_WINDOW_SECONDS = int(os.getenv("EMAIL_REPORT_RATE_LIMIT_WINDOW_SECONDS", "300"))
EMAIL_REPORT_BILL_DAILY_LIMIT = int(os.getenv("EMAIL_REPORT_BILL_DAILY_LIMIT", "20"))
EMAIL_REPORT_RECIPIENT_DAILY_LIMIT = int(os.getenv("EMAIL_REPORT_RECIPIENT_DAILY_LIMIT", "10"))
MAX_TOOL_PAYLOAD_BYTES = int(os.getenv("MAX_TOOL_PAYLOAD_BYTES", "32768"))
MAX_TOOL_CONTEXT_BYTES = int(os.getenv("MAX_TOOL_CONTEXT_BYTES", "8192"))

# Input length limits for user-supplied text fields
MAX_NAME_LEN = 200
MAX_ADDRESS_LEN = 300
MAX_ACCOUNT_NUMBER_LEN = 60
MAX_AMOUNT_LEN = 30
MAX_NOTE_LEN = 2000

# Admin API access for destructive/ops endpoints
ADMIN_API_TOKEN = os.getenv("ADMIN_API_TOKEN", "")
# Local development only: accept "test_" App Store purchases without RevenueCat and unsigned Stripe events.
# Never set in production (the server refuses to start with it), so a missing ENV can't open free unlocks.
ALLOW_TEST_PURCHASES = os.getenv("ALLOW_TEST_PURCHASES", "") == "1"

# IndexNow — instant URL submission to Bing, Yandex, etc.
# Generate once: python3 -c "import uuid; print(uuid.uuid4().hex)"
INDEXNOW_KEY = os.getenv("INDEXNOW_KEY", "b3e8f2a1c4d74e9f8a2b1c3d5e7f9a0b")

# Adaptive thresholds cache TTL (outcomes data changes slowly)
ADAPTIVE_THRESHOLDS_CACHE_TTL_SECONDS = 300

# Extraction validation
DOUBLE_EXTRACTION_THRESHOLD = 5000  # double-extract bills over $5k
MAX_REASONABLE_CHARGE = 500000
MAX_UPLOAD_SIZE_MB = int(os.getenv("MAX_UPLOAD_SIZE_MB", "20"))  # max per-file upload size

# OCR pipeline rollout
OCR_PREPROCESS_ENABLED = os.getenv("OCR_PREPROCESS_ENABLED", "true").lower() == "true"
OCR_ENSEMBLE_ENABLED = os.getenv("OCR_ENSEMBLE_ENABLED", "false").lower() == "true"
OCR_MAX_VARIANTS = int(os.getenv("OCR_MAX_VARIANTS", "3"))
OCR_RECONCILIATION_TOLERANCE_PCT = float(os.getenv("OCR_RECONCILIATION_TOLERANCE_PCT", "2.0"))

OCR_BENCHMARK_TRUTH_FILE = "test_assets/scan_baseline/synthetic_ground_truth.jsonl"
OCR_BENCHMARK_MIN_SCORE = 0.85

# Quality score weights for OCR extraction ranking
OCR_SCORE_PER_LINE_ITEM = 2.0
OCR_SCORE_PER_CPT = 2.5
OCR_SCORE_PER_AMOUNT = 2.0
OCR_SCORE_PER_DESCRIPTION = 1.0
OCR_SCORE_PROVIDER_NAME = 4.0
OCR_SCORE_TOTAL_CHARGED = 5.0
OCR_SCORE_TOTAL_PATIENT_OWES = 3.0
OCR_SCORE_RECON_PENALTY_MULTIPLIER = 1.5
OCR_SCORE_MAX_RECON_PENALTY = 25.0

# Free maps (Leaflet + OSM)
ENABLE_FREE_MAPS = os.getenv("ENABLE_FREE_MAPS", "true").lower() == "true"
MAP_TILE_URL = os.getenv("MAP_TILE_URL", "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png")
MAP_TILE_ATTRIBUTION = os.getenv(
    "MAP_TILE_ATTRIBUTION",
    '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
)
MAP_MAX_ZOOM = int(os.getenv("MAP_MAX_ZOOM", "18"))
GOOGLE_PLACES_API_KEY = os.getenv("GOOGLE_PLACES_API_KEY", "")

# Google Analytics
GA_MEASUREMENT_ID = os.getenv("GA_MEASUREMENT_ID", "G-QHRP0ZQD8K")

# Free geocoder backfill
GEOCODER_FALLBACK_ENABLED = os.getenv("GEOCODER_FALLBACK_ENABLED", "true").lower() == "true"
GEOCODER_REQUEST_DELAY_MS = int(os.getenv("GEOCODER_REQUEST_DELAY_MS", "1000"))

# Search snippet limits (characters) for page titles and meta descriptions
SEO_TITLE_MAX_CHARS = 60
SEO_META_MAX_CHARS = 155

# Google Search Console HTML-tag verification code (the content="..." value only)
GOOGLE_SITE_VERIFICATION = os.getenv("GOOGLE_SITE_VERIFICATION", "")

# State "most expensive hospitals" ranking pages
RANKING_MIN_PROCEDURES = 5   # a hospital needs this many comparable procedures to be graded and ranked
RANKING_MIN_HOSPITALS = 5    # a state needs this many ranked hospitals to get a page
RANKING_TOP_COUNT = 25       # hospitals shown in the most-expensive list
RANKING_BOTTOM_COUNT = 10    # hospitals shown in the least-expensive list

GRADED_LETTERS = ("A", "B", "C", "D", "F")  # billing grades; "N/A" means ungraded
CSV_MARKUP_DECIMALS = 2                     # markup precision in the grades CSV
BADGE_MARKUP_DECIMALS = 1                   # markup precision on the SVG badge, as shown on pages
BADGE_NAME_MAX_CHARS = 44                   # hospital name length on the badge before truncation
BADGE_CACHE_MAX_AGE_SECONDS = 86400         # badges change only when grades are recalculated
BADGE_WIDTH = 420
BADGE_HEIGHT = 72
BADGE_ACCENT_WIDTH = 6                      # colored bar on the badge's left edge
BADGE_TEXT_X = 20

# Guides shown first on /guides/ ("Start here"), in order
FEATURED_GUIDE_SLUGS = (
    ("how-to-get-itemized-hospital-bill", "Step 1"),
    ("common-hospital-billing-errors", "Step 2"),
    ("how-to-dispute-a-medical-bill", "Step 3"),
    ("hospital-financial-assistance-charity-care", "If you can't afford it"),
    ("medical-debt-collections-rights", "If it's in collections"),
    ("medical-bill-negotiation-service-cost", "If you're hiring help"),
)
# Guides shown per topic on /guides/ before "Show all"
GUIDES_PER_TOPIC = 6

# Press pitch drafts: how many states to write (highest median markup first)
PITCH_STATE_COUNT = 5
PITCH_OUTPUT_DIR = "seo/outreach"

# Appended to CSS/JS URLs so a deploy never serves stale styles from browser caches
ASSET_VERSION = (os.getenv("RAILWAY_GIT_COMMIT_SHA") or os.getenv("ASSET_VERSION") or "dev")[:8]

# Example itemized bill on the homepage (illustrative charges; Medicare rates are looked up live)
# Services people most often price ahead, with a shorter name than the price list uses
HOMEPAGE_PRICES = {"99284": "ER visit, level 4", "73721": "Knee or hip MRI", "74177": "CT of the abdomen",
                   "45378": "Colonoscopy", "85025": "Blood count", "77067": "Mammogram"}
HOMEPAGE_EXAMPLE_BILL = (
    {"code": "99285", "desc": "Emergency visit, level 5", "amount": 4500.00, "flag": "Level 5 is for the most complex emergency visits. This one ended with a splint, so ask whether a lower level fits."},
    {"code": "73610", "desc": "X-ray, ankle, 3 views", "amount": 610.00, "flag": ""},
    {"code": "80053", "desc": "Comprehensive metabolic panel", "amount": 198.00, "flag": ""},
    {"code": "80048", "desc": "Basic metabolic panel", "amount": 142.00, "flag": "Already included in the comprehensive panel."},
    {"code": "36415", "desc": "Blood draw", "amount": 38.00, "flag": ""},
    {"code": "36415", "desc": "Blood draw", "amount": 38.00, "flag": "Billed twice for one draw."},
)

# Itemized-bill requests: HIPAA right of access gives the hospital 30 days (45 CFR 164.524(b)(2))
ITEMIZED_RESPONSE_DAYS = 30
ITEMIZED_LOOKUP_LIMIT = 8

# Good Faith Estimate vs bill check (patient-provider dispute resolution, PPDR).
# Source: https://www.cms.gov/initiatives/your-patient-rights/medical-bill-rights/get-help/dispute-bill
# (page last modified 10/02/2026 per CMS; read 2026-11-16) and CMS's PPDR guidance PDF
# https://www.cms.gov/cciio/resources/regulations-and-guidance/downloads/good-faith-estimate-patient-provider-dispute-resolution-process-for-uninsured-or-self-pay-individuals.pdf
# Eligible: no insurance, or insurance not used and the provider was told so; care on or after 2022-01-01.
# The bill must be at least GFE_DISPUTE_THRESHOLD_USD above the estimate from the same provider or facility.
# Start within GFE_DISPUTE_DEADLINE_DAYS calendar days of the date on the initial bill.
# The fee is non-refundable and is deducted from what is owed if the dispute is decided for the patient.
# A reviewer can leave the bill as-is when the extra charges could not reasonably have been anticipated.
GFE_DISPUTE_THRESHOLD_USD = 400
GFE_DISPUTE_DEADLINE_DAYS = 120
GFE_DISPUTE_FEE_USD = 25
GFE_DISPUTE_INFO_URL = "https://www.cms.gov/initiatives/your-patient-rights/medical-bill-rights/get-help/dispute-bill"
GFE_DISPUTE_FILING_URL = "https://nsa-idr.cms.gov/billdisputes/s/"
GFE_MAX_AMOUNT_USD = 10_000_000
GFE_FIELD_MAX_CHARS = 200

# MCP endpoint (/mcp) for AI assistants such as ChatGPT and Claude
MCP_PROTOCOL_VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26")
MCP_MAX_PRICE_ROWS = 10
PASTE_MAX_CHARS = 60000  # charges pasted as text instead of photographed
PASTE_MAX_LINES = 200
OPENAI_APPS_CHALLENGE = os.getenv("OPENAI_APPS_CHALLENGE", "")
CASH_REPORT_PUBLISHED = "2026-12-26"
CASH_REPORT_MIN_HOSPITALS_PER_SERVICE = 300
CASH_REPORT_MIN_HOSPITALS_PER_STATE = 10
CASH_REPORT_MIN_HOSPITALS_PER_STATE_SERVICE = 5
CITY_PRICES_MIN_HOSPITALS = 3  # a city compares a service only when this many hospitals post a cash price for it
CITY_PRICES_MIN_SERVICES = 5
CASH_REPORT_STATE_SERVICES = ("99283", "99284", "99285", "96360", "70450", "74177", "70551", "72148", "71046", "76700", "77067", "45378", "93000", "80053", "85025", "36415")
PRICE_FILE_TRACKER_MIN_FILES_PER_STATE = 10
PRICE_FILE_FIRST_DATE = "2021-01-01"  # the federal price file rule took effect, so an earlier file date is a misreading
PRICE_FILE_MAX_DAYS_AHEAD = 92  # some hospitals post next quarter's file early; a date beyond that is a misreading
PRICE_FILE_RECENT_DAYS = 183
PRICE_FILE_LINKS_SHOWN = 4  # hospital pages named for one shared file
MCP_SERVER_VERSION = "1.0.0"
MCP_LINK_TAG = "utm_source=ai_assistant&utm_medium=mcp"

# Research report: procedures shown and the minimum hospitals behind any published figure
REPORT_CODES = ("99283", "99284", "99285", "71046", "74177", "70551", "73721", "77067", "80053", "85025", "45378", "93000")
REPORT_MIN_HOSPITALS = 20
REPORT_STATE_CODE = "99284"
REPORT_MIN_STATE_HOSPITALS = 5
# The 2026 Insurer Denial Report (/research/2026-insurer-denial-report/): pinned to one CMS claims year so cited numbers don't move.
INSURER_REPORT_YEAR = 2025
INSURER_REPORT_PRIOR_YEAR = 2024
INSURER_REPORT_PUBLISHED = "2026-12-18"
INSURER_REPORT_MIN_CLAIMS = 1_000_000  # an insurer or state needs this many in-network claims to be ranked
INSURER_REPORT_MIN_APPEALS = 20  # the same floor the insurer pages use before showing an overturn rate

# Billing contact discovery (scripts/discover_billing_contacts.py)
BILLING_CONTACT_USER_AGENT = "BillKarmaBot/1.0 (+https://billkarma.app/about/)"
BILLING_CONTACT_TIMEOUT_SECONDS = 10
BILLING_CONTACT_MIN_INTERVAL_SECONDS = 1.0
BILLING_CONTACT_MAX_PAGES = 6  # per hospital, homepage included
BILLING_CONTACT_MAX_NAV_LINKS = 2
BILLING_CONTACT_MAX_HOST_FAILURES = 3
BILLING_CONTACT_KEYWORD_WINDOW_CHARS = 200
BILLING_CONTACT_NAME_MIN_TOKEN_CHARS = 4
BILLING_CONTACT_CALL_CUE_CHARS = 40
BILLING_CONTACT_MAIL_CUE_CHARS = 80
BILLING_CONTACT_PROMPT_CHARS = 160  # "Billing ... Questions? Call us. 866..." still counts as one billing line

# Spanish section (/es/). Machine-drafted: leave off until a native speaker has reviewed it.
ES_PAGES_ENABLED = os.getenv("ES_PAGES_ENABLED", "false").lower() == "true"
# The Spanish appeals pages and Spanish denial/appeal guides, separately, until a native speaker has reviewed them.
ES_APPEALS_ENABLED = os.getenv("ES_APPEALS_ENABLED", "false").lower() == "true"

# Partner referral links (/scan?ref=partner-slug)
REFERRAL_COOKIE_NAME = "bk_ref"
REFERRAL_COOKIE_MAX_AGE_SECONDS = 60 * 60 * 24 * 30
REFERRAL_CODE_PATTERN = r"[a-z0-9-]{1,40}"
PARTNER_REPORT_DAYS = 90
# A partner's own code on the denial-check widget, its links and its appeal counts. Two characters or more, so the
# one-letter traffic sources (x) are never taken for a partner.
PARTNER_REF_PATTERN = r"[a-z0-9-]{2,40}"
# Height of the denial-check widget iframe in the partner snippet, in pixels: enough for a 320px-wide phone column.
DENIAL_WIDGET_HEIGHT = {"regular": 360, "compact": 250}
PARTNER_CONTACT_EMAIL = os.getenv("PARTNER_CONTACT_EMAIL", "support@billkarma.app")

GUIDE_CATEGORY_MIN_INDEXED = 3  # a topic page with fewer guides is a repeat of the guides themselves

# Hospital x procedure pages
# 0 keeps these pages out of the sitemap: 40,000 near-alike pages on a young site kept Google from reading the good ones.
# They stay open and linked from each hospital, marked noindex. Raise it once Google reads the rest.
HOSPITAL_PROCEDURE_SITEMAP_MAX = 0
HOSPITAL_PROCEDURE_ALTERNATIVES = 5
HOSPITAL_PROCEDURE_MIN_HOSPITALS = 30  # codes priced by fewer hospitals are noindex and left out of the sitemap

# Backstops on what we pay for in any 24 hours, whoever asks (see spend_limits.py).
AI_READS_PER_DAY = int(os.getenv("AI_READS_PER_DAY", "3000"))  # one scan makes several
AI_TEXTS_PER_DAY = int(os.getenv("AI_TEXTS_PER_DAY", "500"))  # chat, strategy, negotiation, hospital replies
EMAILS_PER_DAY = int(os.getenv("EMAILS_PER_DAY", "500"))
FREE_REPORT_EMAILS_PER_DAY = 200  # reports nobody paid for; the rest of EMAILS_PER_DAY is left for receipts and paid links
FREE_REPORT_EMAILS_PER_IP = 5
# Free-scan limits (see scan_limits.py). All are counts over the last 24 hours.
SCAN_DAILY_LIMIT_PER_VISITOR = int(os.getenv("SCAN_DAILY_LIMIT_PER_VISITOR", "3"))  # web: successful scans per browser
SCAN_DAILY_LIMIT_PER_IP = int(os.getenv("SCAN_DAILY_LIMIT_PER_IP", "20"))  # web: attempts per network address; phone carriers share them
SCAN_DAILY_LIMIT_PER_DEVICE = int(os.getenv("SCAN_DAILY_LIMIT_PER_DEVICE", "6"))  # app: successful scans per phone
SCAN_DAILY_LIMIT_PER_DEVICE_IP = int(os.getenv("SCAN_DAILY_LIMIT_PER_DEVICE_IP", "20"))  # app: attempts per address; carriers share them
SCAN_DAILY_LIMIT_TOTAL = int(os.getenv("SCAN_DAILY_LIMIT_TOTAL", "400"))  # every scan, web and app
SCAN_FREE_SHARE = 0.8  # the last fifth of the day's scans is kept for people who have paid
UNLOCK_TRIES_PER_HOUR = 30
APPEAL_KEEP_DENIAL_PAGES_DAYS = 14  # after the appeal is sent, when no tracking told us the letter left the printer
WEB_INCLUDED_SENDS_MAX_REFUNDS = 2
ACCOUNT_TRIES_PER_HOUR = 20
EXTRA_READS_PER_IP_PER_DAY = 30  # added insurance statements and new statements to verify
SCAN_MAX_PDF_PAGES = 40  # one PDF counts as one page above, and every page inside it costs reading time
SCAN_MAX_PAGES = 10  # bill pages, and separately insurance pages, in one scan
SCAN_MAX_REQUEST_MB = 60  # the whole upload; refused before it is read into memory

# Mobile app
MOBILE_TOKEN_BYTES = 32
MOBILE_REGISTER_LIMIT_PER_HOUR = 60  # per IP; carrier and office networks share addresses
MOBILE_SCAN_MAX_PAGES = SCAN_MAX_PAGES
MOBILE_EVENT_PROPS_MAX_BYTES = 2048
MOBILE_PLUS_CACHE_SECONDS = 600
MOBILE_HOSPITAL_SEARCH_LIMIT = 10
MOBILE_NEARBY_HOSPITALS = 6  # shown to tap during setup, nearest first
MOBILE_SEARCHES_PER_HOUR = 300  # the app searches at every pause in typing, so one name can take several
MOBILE_EVENT_NAMES = {
    "onboarding_step_viewed", "onboarding_completed", "onboarding_skipped",
    "hospital_insight_shown",
    "scan_source_opened", "scan_source_left", "purchase_started", "purchase_stopped",  # app_funnel.py
    "scan_started", "scan_succeeded", "scan_failed", "scan_saved_for_later", "waiting_scan_read", "waiting_scan_failed",
    "waiting_scan_deleted", "waiting_scan_try_now", "waiting_scan_notify",
    "price_check_opened", "price_check_searched", "price_procedure_viewed", "price_hospital_viewed", "price_script_copied", "price_call_tapped", "price_from_bill_tapped",
    "collector_opened", "collector_letter_made", "collector_letter_shared", "collector_letter_copied", "collector_marked_sent",
    "collector_reminders_on", "collector_cfpb_tapped", "collector_scan_bill_tapped", "collector_mail_tapped",
    "own_price_shown", "own_price_opened", "own_price_unlock_tapped", "own_price_letter_shared", "own_price_script_copied", "own_price_source_opened", "own_price_mail_tapped",
    "teaser_viewed", "clean_result_viewed",
    "paywall_viewed", "paywall_plan_selected", "paywall_closed", "exit_offer_viewed",
    "purchase_completed",
    "letter_shared", "phone_script_viewed", "call_logged", "result_shared",
    "notification_prompt_shown", "notification_prompt_accepted",
    "review_prompt_requested", "data_deleted",
    "outcome_reported", "win_shared", "signin_prompt_shown", "signin_completed", "letter_emailed", "assistance_policy_shown", "assistance_form_prefilled", "assistance_sent", "confirm_shown", "confirm_fixed", "confirm_skipped", "processing_question_answered", "processing_questions_skipped", "hold_call_started", "hold_call_human", "hold_call_connected", "hold_call_missed", "hold_call_failed", "hold_call_purchased", "outcome_verified", "outcome_verify_failed", "improve_prompt_shown", "improve_consent", "eob_prompt_shown", "eob_added", "insurance_check", "send_screen_viewed", "letter_sent", "call_started", "call_notes_saved", "assistance_checked", "assistance_letter_made",
    "payment_plan_letter_made",
    "timeline_viewed", "follow_up_started", "reply_recorded",
    "mail_option_viewed", "mail_started", "mail_address_checked", "mail_recipient_confirmed", "mail_review_viewed",
    "mail_checkout_opened", "mail_paid", "mail_canceled", "mail_included_used",
    # Appeals tab
    "appeals_intro_viewed", "appeals_sample_opened", "appeal_scanned", "appeal_entered", "appeal_from_bill", "appeal_checked", "appeal_pages_added", "appeal_pdf_shared",
    "appeal_sent", "appeal_decision", "appeal_deleted", "appeal_fax_paid", "appeal_helper_invited", "appeal_helper_joined",
    "referral_shared",
    # Sent by the app but dropped until December 2026, because they were missing here.
    "address_call_cancelled", "address_call_found", "address_call_opened", "address_call_started", "address_call_used", "appeal_answer_letter",
    "appeal_letter_teaser", "appeal_letter_viewed", "appeal_review_news", "appeal_step", "appeal_undo", "assistance_decision_recorded",
    "assistance_form_opened", "assistance_mail_tapped", "assistance_policy_opened", "buddy_note_opened", "collector_address_lookup",
    "collector_known_address_used", "collector_settlement_letter_made", "collector_settlement_lookup", "collector_settlement_mail_tapped",
    "collector_settlement_result_recorded", "credit_item_checked", "credit_mail_tapped", "credit_marked_sent", "credit_online_dispute_opened",
    "itemized_mail_tapped", "itemized_request_viewed", "itemized_shared", "letter_answer_recorded", "letter_next_step_link", "letter_send_again",
    "letter_viewed", "purchase_approved_later", "settlement_letter_made", "settlement_mail_tapped", "settlement_result_recorded", "settlement_shared",
    "surprise_bill_call_tapped", "surprise_bill_complaint_opened", "surprise_bill_shown",
}
MOBILE_BILL_TYPES = {"er", "hospital_stay", "surgery", "lab_imaging", "doctor", "other"}
MOBILE_AMOUNT_BANDS = {"under_500", "500_2k", "2k_10k", "over_10k", "unsure"}
MOBILE_INSURANCE_STATUSES = {"insured", "uninsured", "unsure"}
MOBILE_SITUATIONS = {"unexpected", "too_high", "confusing", "out_of_network", "collections", "denied", "cant_afford"}
MOBILE_DUE_BANDS = {"this_week", "this_month", "past_due", "unsure"}
MOBILE_ATTRIBUTION_SOURCES = {"tiktok", "instagram", "youtube", "reddit", "google", "article", "friend", "other"}
MOBILE_ONBOARDING_VARIANTS = {"A", "B"}
REVENUECAT_API_URL = "https://api.revenuecat.com/v1/subscribers"
# "2" reads customers with a V2 secret key (the only kind new RevenueCat projects issue); "1" uses the legacy endpoint.
REVENUECAT_API_VERSION = os.getenv("REVENUECAT_API_VERSION", "2")
REVENUECAT_V2_URL = "https://api.revenuecat.com/v2"
REVENUECAT_PROJECT_ID = os.getenv("REVENUECAT_PROJECT_ID", "")  # empty: use the key's only project
REVENUECAT_SECRET_API_KEY = os.getenv("REVENUECAT_SECRET_API_KEY", "")
REVENUECAT_WEBHOOK_AUTH = os.getenv("REVENUECAT_WEBHOOK_AUTH", "")
REVENUECAT_REPORT_PRODUCT_ID = os.getenv("REVENUECAT_REPORT_PRODUCT_ID", "bk_report_unlock")
REVENUECAT_REPORT_OFFER_PRODUCT_ID = os.getenv("REVENUECAT_REPORT_OFFER_PRODUCT_ID", "bk_report_unlock_offer")
# The letter and one certified mailing of it, bought together in the app. One purchase mails one letter.
REVENUECAT_MAILED_PRODUCT_ID = os.getenv("REVENUECAT_MAILED_PRODUCT_ID", "bk_letter_mailed")
REVENUECAT_PLUS_ENTITLEMENT = os.getenv("REVENUECAT_PLUS_ENTITLEMENT", "plus")
IOS_APP_ID = os.getenv("IOS_APP_ID", "")
APP_STORE_ID = os.getenv("APP_STORE_ID", "")

# Sign in with Apple (optional accounts for the iOS app)
APPLE_BUNDLE_ID = os.getenv("APPLE_BUNDLE_ID", "app.billkarma.ios")
APPLE_ISSUER = "https://appleid.apple.com"
APPLE_KEYS_URL = "https://appleid.apple.com/auth/keys"
APPLE_TOKEN_URL = "https://appleid.apple.com/auth/token"
APPLE_REVOKE_URL = "https://appleid.apple.com/auth/revoke"
APPLE_SIGNIN_KEY_ID = os.getenv("APPLE_SIGNIN_KEY_ID", "")
APPLE_SIGNIN_TEAM_ID = os.getenv("APPLE_SIGNIN_TEAM_ID", "")
APPLE_SIGNIN_PRIVATE_KEY = os.getenv("APPLE_SIGNIN_PRIVATE_KEY", "").replace("\\n", "\n")
APPLE_CLIENT_SECRET_TTL_SECONDS = 300
APPLE_HTTP_TIMEOUT_SECONDS = 15

# Medicare rate coverage. A table smaller than this only holds the built-in samples, not the CMS fee schedule.
MIN_FULL_MEDICARE_RATE_COUNT = 1000
LAB_RATE_MARKER_CODE = "80053"  # a common blood test that only exists once the lab fee schedule is loaded

# A scan whose line items differ from the bill total by more than this is probably misread.
READ_CHECK_TOLERANCE = 0.10
READ_CHECK_MIN_GAP = 25.0
MAX_HOUSEHOLD_SIZE = 20

# Federal Poverty Guidelines, 48 contiguous states + DC. Source: HHS ASPE, in effect from 2026-01-13.
# Update every January: https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines
FPL_YEAR = 2026
FPL_ONE_PERSON = 15960
FPL_EACH_ADDITIONAL_PERSON = 5680
# Alaska and Hawaii have their own, higher guidelines: (one person, each additional person).
FPL_BY_STATE = {"AK": (19950, 7100), "HI": (18360, 6530)}
FPL_STATE_ZIP_PREFIXES = {"995": "AK", "996": "AK", "997": "AK", "998": "AK", "999": "AK", "967": "HI", "968": "HI"}
MAX_FPL_PERCENT = 5000
FREE_CARE_HOUSEHOLD_SIZES = 10  # household sizes offered on the free-care pages

# The Medicare year used for charges with no date, for hospital price comparisons and on pages. A dated charge uses its own
# year (validators.pricing). 2027 rates are loaded beside 2026 (cms_loader.RAW_CMS_URLS_2027); move these to 2027 only
# together with the pages that say "2026" and the hospital price benchmarks.
MEDICARE_PFS_YEAR = 2026
MEDICARE_OPPS_YEAR = 2026
NCCI_EDITS_VERSION = "2027 Q1, v33.0"

# EOB check: the bill matches the insurer's statement when it asks for no more than this much extra.
EOB_MATCH_TOLERANCE_DOLLARS = 5.0

# Billing contact details read off a bill (B13.3).
BILLING_PHONE_DIGITS = (10, 11)
MAX_BILLING_ADDRESS_LEN = 300
SENT_CHANNELS = {"email", "call", "mail", "portal"}

# Dispute timeline: when to expect a reply. The letter asks for one within 30 days; that is a request, not a legal deadline.
REPLY_DAYS = 30
MAIL_TRANSIT_DAYS = 5  # added when we don't know the delivery date
CALL_CHECK_BACK_DAYS = 14
REPLY_KINDS = {"needs_info", "payment_plan", "other"}  # "lowered" and "no_change" are outcomes
US_DAY_OFFSET_HOURS = 8  # stored times are UTC; dates shown to people are US days

# "Mail it for me": certified letters through Lob. Off until the Lob account, the terms and a pilot are done.
MAIL_LETTERS_ENABLED = os.getenv("MAIL_LETTERS_ENABLED", "0") == "1"
MAIL_LETTER_PRICE_CENTS = int(os.getenv("MAIL_LETTER_PRICE_CENTS", "1499"))
# Faxing an appeal through Sinch. Off until the keys are set and the appeal_fax flag is on at /ops/flags.
SINCH_PROJECT_ID = os.getenv("SINCH_PROJECT_ID", "")
SINCH_KEY_ID = os.getenv("SINCH_KEY_ID", "")
SINCH_KEY_SECRET = os.getenv("SINCH_KEY_SECRET", "")
FAX_FROM_NUMBER = os.getenv("FAX_FROM_NUMBER", "")  # Sinch uses the account's first number when empty
FAX_PRICE_CENTS = int(os.getenv("FAX_PRICE_CENTS", "599"))
FAX_MAX_PAGES = int(os.getenv("FAX_MAX_PAGES", "40"))
FAX_MAX_RETRIES = 3  # Sinch redials a busy or failed line this many times before giving up
FAX_GIVE_UP_HOURS = 6  # a fax with no answer from the service at all: refund it so the person can send it another way
FAX_WATCH_MINUTES = 10  # a fax with no answer after this long is looked up every hour
MAIL_PAYMENT_PURPOSE = "mail_letter"
MAIL_CONSENT_VERSION = "2026-12"
MAIL_KINDS = {"dispute", "follow_up", "own_price", "assistance", "itemized", "settlement"}
# Letters that aren't a dispute: they stay off the dispute timeline, so a follow-up never cites them as the first letter.
NON_DISPUTE_MAIL_KINDS = {"assistance", "itemized", "settlement"}
# A settlement result above this is a typo, not a medical bill.
SETTLEMENT_MAX_BALANCE = 2_000_000
# How many scanned bills must print the same billing address before we suggest it for a hospital whose bill didn't print one.
DIRECTORY_MIN_BILLS = 3
# Different people (phones) whose delivered letters must agree before a typed address is suggested to everyone.
DIRECTORY_MIN_DELIVERIES = 2
ADDRESS_CALLS_PER_BILL = 3
# Hospitals listed by NPI whose phone the hourly job looks up in the CMS NPI Registry.
NPI_PHONE_BATCH = 800  # about 4 minutes at the registry pause; the gaps fill in a few hours, not a day
ADDRESS_CALLS_PER_DEVICE_PER_DAY = 3
# A reply after this many days is a different conversation, not an answer to the letter.
REPLY_TIME_MAX_DAYS = 180
COLLECTOR_LOOKUPS_PER_HOUR = 30
# Letters with no bill, whose details live only on the phone: answering a debt collector, and disputing a medical
# collection with a credit bureau.
NO_BILL_MAIL_KINDS = {"collector", "credit_bureau"}
# Where each nationwide credit bureau takes disputes by mail, and its free online dispute page. Kept here so a changed
# P.O. Box is fixed without an app update. Checked against each bureau's own dispute page, December 2026.
CREDIT_BUREAUS = [
    {"id": "equifax", "label": "Equifax", "name": "Equifax Information Services LLC", "line1": "P.O. Box 740256",
     "city": "Atlanta", "state": "GA", "zip": "30374-0256",
     "online_url": "https://www.equifax.com/personal/credit-report-services/credit-dispute/"},
    {"id": "experian", "label": "Experian", "name": "Experian", "line1": "P.O. Box 4500",
     "city": "Allen", "state": "TX", "zip": "75013", "online_url": "https://www.experian.com/help/dispute-credit/"},
    {"id": "transunion", "label": "TransUnion", "name": "TransUnion Consumer Solutions", "line1": "P.O. Box 2000",
     "city": "Chester", "state": "PA", "zip": "19016-2000", "online_url": "https://www.transunion.com/credit-disputes/dispute-your-credit"},
]  # own_price: asking to be billed at the hospital's posted cash prices; assistance: a charity care application; itemized: a request for the itemized bill
MAIL_MAX_PAGES = 6  # Lob charges more above this
MAIL_MAX_TEXT_LEN = 30_000
MAIL_MAX_TEXT_LINES = 400
MAIL_NAME_MAX_LEN = 40  # Lob's limits
MAIL_LINE_MAX_LEN = 64
MAIL_ORDER_ID_BYTES = 18
MAIL_LETTERS_PER_DAY = 5
MAIL_CHECKS_PER_HOUR = 30
# Lob charges for each address lookup, and people look addresses up before they pay. Counts over 24 hours (see spend_limits.py).
MAIL_LOOKUPS_PER_DEVICE = int(os.getenv("MAIL_LOOKUPS_PER_DEVICE", "30"))  # five letters take about 20
MAIL_LOOKUPS_PER_IP = int(os.getenv("MAIL_LOOKUPS_PER_IP", "40"))  # carriers share addresses
MAIL_LOOKUPS_TOTAL = int(os.getenv("MAIL_LOOKUPS_TOTAL", "200"))  # the most one bad day can cost
# Of those, the most that people who haven't paid for anything can use, so free accounts can't use up the day and
# block paying customers' letters.
MAIL_STATUS_CHECKS_PER_ORDER = 60  # Stripe lookups per order in the rate-limit window; the app asks a few times after paying
MAIL_STATUS_CHECKS_PER_DEVICE = 150
MOBILE_EVENTS_PER_DEVICE = 600  # analytics events per device in the rate-limit window; more are dropped quietly
MAIL_LOOKUPS_UNPAID_TOTAL = int(os.getenv("MAIL_LOOKUPS_UNPAID_TOTAL", "100"))
MAIL_CHECK_REUSE_SECONDS = 3600
MAIL_CANCEL_MARGIN_MINUTES = 15  # stop offering it this long before Lob's own deadline
MAIL_CANCEL_MINUTES = 225  # when Lob doesn't say: it allows 4 hours by default
MAIL_CANCEL_RETRY_SECONDS = 300
MAIL_GIVE_UP_HOURS = 24
MAIL_ALERT_HOURS = 3  # tell the team about paid letters the printer hasn't taken
MAIL_STUCK_MINUTES = 15
STATEMENTS_PER_BILL_PER_DAY = 5  # insurance statements read for one bill on the website
MAIL_WATCH_HOURS = 72  # how long a new letter is read from Lob every hour, not just daily
MAIL_CHECKOUT_HOURS = 25  # Stripe's checkout page lasts 24
MAIL_NO_SCAN_DAYS = 14
MAIL_KEEP_TEXT_DAYS = 90
MAIL_JOB_SECONDS = 3600
# Following letters to collectors, credit bureaus and hospitals (mail_letters.py, letter_answers.py; the legal sources are there).
BUREAU_INVESTIGATION_DAYS = 30
BUREAU_LONGEST_INVESTIGATION_DAYS = 45
BUREAU_NOTICE_BUSINESS_DAYS = 5
SETTLEMENT_PAY_BUSINESS_DAYS = 10  # what our offer letters promise once the written agreement arrives
LETTERS_LISTED = 200
LOB_WEBHOOK_SECRET = os.getenv("LOB_WEBHOOK_SECRET", "").strip()  # pasted by hand, so a stray space or line break is dropped
LOB_TIMEOUT_SECONDS = 30
WEBHOOK_TOLERANCE_SECONDS = 300

# Self-checking extraction (B14.1)
OCR_LINE_MATH_TOLERANCE = 1.0
OCR_MAX_LINE_REREADS = 3
OCR_REREAD_MAX_SIDE_PX = 3000
OCR_MAX_CONFIRM_LINES = 5

# Accuracy gate (B14.2): a deploy is blocked when amount or code accuracy drops by more than this many points.
OCR_GATE_MAX_DROP_PCT = 1.0
DENIAL_BENCHMARK_DIR = "data/denial_benchmark"
OCR_GATE_METRICS = ("amount_accuracy", "cpt_accuracy")
OCR_GATE_SUITES = (
    ("synthetic", "data/ocr_benchmark/manifest.json", "data/ocr_benchmark/baseline.json"),
    ("golden", "data/ocr_benchmark/golden_manifest.json", "data/ocr_benchmark/golden_baseline.json"),
)

DATA_IMPROVEMENT_CONSENT_VERSION = "1"
OCR_QUALITY_RUN_STATUS = "ocr_weekly"
OCR_QUALITY_WINDOW_DAYS = 7

# Hospital charity care policies (B14.6)
HCAI_POLICIES_SITEMAP = "https://hcai.ca.gov/hospital_policies-sitemap.xml"
POLICY_FETCH_DELAY_SECONDS = 1.0
POLICY_MAX_TEXT_CHARS = 60000
CA_CHARITY_CARE_FPL_FLOOR = 400

# Insurer-specific prices from hospital files (B14.3)
MRF_MAX_AGE_DAYS = 400
INSURER_RATE_TOLERANCE = 1.10

# Verified outcomes (B14.4)
OUTCOME_MIN_SAMPLE = 10
VERIFY_REWARD_PLUS_DAYS = 90
# The reward is for a bill someone paid to unlock, at least this many days before the lower statement: a dispute takes time,
# and a free bill with an edited copy of itself mustn't earn paid Plus.
VERIFY_REWARD_MIN_DAYS = int(os.getenv("VERIFY_REWARD_MIN_DAYS", "7"))
VERIFY_NAME_MATCH_MIN_SHARED_WORDS = 2

# B16: stricter findings. Each rule change is behind its own flag, off until scripts/finding_diff.py has been read by hand.
# The quantity rule's diff was read on December 26, 2026: the old rule called every unit after the first "extra", $9,555 on a
# correct 40-unit infusion. The new one flags only units over Medicare's daily limit, so it is on unless turned off.
QUANTITY_RULE_V2 = os.getenv("QUANTITY_RULE_V2", "true").lower() == "true"
# Read by hand on December 27, 2026: the old rule questioned every level 4 and 5 visit, even beside a CT scan that supports it.
ER_LEVEL_RULE_V2 = os.getenv("ER_LEVEL_RULE_V2", "true").lower() == "true"
DUPLICATE_MODIFIERS = os.getenv("DUPLICATE_MODIFIERS", "false").lower() == "true"
# Read by hand on December 27, 2026: without it, a person with insurance was told their normal share was "above Medicare
# pricing", though the insurer had already cut the price it compared.
INSURED_PRICE_INFO_ONLY = os.getenv("INSURED_PRICE_INFO_ONLY", "true").lower() == "true"
# Owing this much of the charges or more means an insurer took nothing off
INSURER_DISCOUNT_MAX_SHARE = 0.98

# ER level: services that support a level 4 or 5 visit (CPT code ranges, inclusive)
ER_ADVANCED_IMAGING_RANGES = ((70450, 70498), (71250, 71275), (72125, 72133), (73200, 73206), (74150, 74178),
                              (70540, 70553), (72141, 72158), (73218, 73225), (74181, 74185), (76536, 76882))
ER_IV_RANGE = (96360, 96379)
ER_CRITICAL_CARE_CODES = {"99291"}
ER_LAB_RANGE = (80047, 89398)
ER_LAB_PANEL_MIN_CODES = 3

# Modifiers (B16.3): a repeat with one of these is not a duplicate
REPEAT_MODIFIERS = {"91", "76", "77", "50", "59", "XE", "XS", "XP", "XU"}
SIDE_MODIFIERS = {"RT", "LT"}
COMPONENT_MODIFIERS = {"26", "TC"}
DISTINCT_SERVICE_MODIFIERS = {"59", "XE", "XS", "XP", "XU"}
COMMONLY_REPEATED_CODES = {"36415"}  # plus every lab code (80047-89398)
NSA_HELP_DESK_PHONE = "1-800-985-3059"  # CMS No Surprises Help Desk
NSA_COMPLAINT_URL = "https://www.cms.gov/nosurprises/consumers/complaints-about-medical-billing"
OUT_OF_NETWORK_WORDS = ("out of network", "out-of-network", "non-par", "nonpar", "non participating")
# Paywall: Plus is pre-selected for someone who says they can't afford it and owes more than this (B15.3).
PLUS_DEFAULT_MIN_OWED = 2000

# Free checks (B15.4), the welcome-screen proof line and hospital grades (B15.6)
FREE_CHECKS_LIMIT = 3
VERIFIED_STATS_MIN_TOTAL = 10000
VERIFIED_STATS_MIN_BILLS = 50
GRADE_MIN_PROCEDURES = 20  # the app waits for this many before it shows a grade; the website grades from RANKING_MIN_PROCEDURES

# B17: "we wait on hold for you". Off until the 20-call test in the guide passes.
HOLD_CALLS_ENABLED = os.getenv("HOLD_CALLS_ENABLED", "false").lower() == "true"
PLUS_HOLD_CALLS_PER_BILL = 3
HOLD_CALL_OPEN = (8, 0)        # hospital's local time, weekdays
HOLD_CALL_CLOSE = (16, 30)
HOLD_CALL_USER_RING_SECONDS = 30
HOLD_CALL_MAX_MINUTES = 90
HOLD_CALL_DAILY_BUDGET_CENTS = int(os.getenv("HOLD_CALL_DAILY_BUDGET_CENTS", "5000"))
HOLD_CALL_COST_ESTIMATE_CENTS = 250
HOLD_CALL_PRODUCT_ID = "bk_hold_call"
PHONE_VERIFY_VALID_DAYS = 30
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER", "")
TWILIO_VERIFY_SERVICE_SID = os.getenv("TWILIO_VERIFY_SERVICE_SID", "")
HOLD_DISCLOSURE = ("Hi, thank you for picking up. This is an automated assistant holding for a patient. "
                   "I'm connecting them now; it'll take a few seconds.")
HOLD_USER_MISSED_MESSAGE = "Sorry, the patient isn't available right now. They'll call back. Thank you."
# Address calls: the hold call, but when a person answers we ask one question ourselves, the mailing address for written
# billing disputes, and read it back. The answer goes into billing_directory for everyone. Off until the wording is reviewed.
ADDRESS_CALLS_ENABLED = os.getenv("ADDRESS_CALLS_ENABLED", "false").lower() == "true"
ADDRESS_CALL_ASK = ("Hi, thanks for picking up. This is an automated assistant calling for a patient of yours, and this call is "
                    "transcribed. I have one quick question: what's the mailing address for written billing disputes?")
ADDRESS_CALL_ASK_AGAIN = "Sorry, I didn't catch all of that. Could you say the full mailing address, including the ZIP code?"
ADDRESS_CALL_THANKS = "That's everything. Thank you so much for your help. Goodbye."
ADDRESS_CALL_HANDOFF = "Thank you. I'll connect the patient now; it'll take a few seconds."
ADDRESS_CALL_NO_HANDOFF = ("Thank you. The patient will call you directly about this account. Goodbye.")
ADDRESS_CALL_MAX_ASKS = 2

OCR_MAX_IMAGE_PIXELS = 60_000_000  # refuse decompression bombs

# Abuse limits for hold calls and SMS codes (each code costs money, and a victim's number must not be pumped)
SMS_CODES_PER_DEVICE_PER_HOUR = 5
SMS_CODES_PER_NUMBER_PER_HOUR = 3
SMS_CODES_TOTAL_PER_DAY = int(os.getenv("SMS_CODES_TOTAL_PER_DAY", "300"))  # every device together: Twilio charges per code
SMS_CHECKS_PER_DEVICE_PER_HOUR = 10
HOLD_CALL_REQUESTS_PER_DEVICE_PER_HOUR = 10

# First-time read of charity care policies in production: a few big California cities, once, when none are stored yet.
ASSISTANCE_POLICY_AUTO_REFRESH = os.getenv("ASSISTANCE_POLICY_AUTO_REFRESH", "true").lower() == "true"
ASSISTANCE_POLICY_AUTO_CITIES = ("San Diego", "Los Angeles")
ASSISTANCE_POLICY_AUTO_LIMIT = 20

MOBILE_JSON_MAX_BYTES = 100_000  # mobile JSON bodies are tiny; uploads use multipart and have their own limit

# B16.5: lines whose code or revenue code points to a drug or supply, where a Medicare comparison is weak
DRUG_SUPPLY_CODE_PREFIXES = ("J", "A", "C", "Q")
DRUG_SUPPLY_REVENUE_CODES = {"250", "251", "252", "270", "271", "272", "636"}
MILEAGE_CODES = {"A0425", "A0435", "A0436"}  # ambulance miles: one unit is one mile, so a high quantity is normal
AMBULANCE_CODES = MILEAGE_CODES | {f"A04{n}" for n in range(26, 35)}
LLM_REVIEW_ENABLED = os.environ.get("LLM_REVIEW_ENABLED", "false").lower() == "true"

# B16.8: bump with any rule change so old reports can be rechecked
RULES_VERSION = "2026-12-27"
RECHECK_DAYS = 90
APPLE_REFUND_URL = "https://reportaproblem.apple.com"

# B16.7: learning from hospital replies
REJECTION_REASONS = ("documentation_provided", "modifier", "correct_as_billed", "other")
REJECTED_OUTCOMES = ("no_change", "denied")
RULE_DEMOTE_PRECISION = 0.3
RULE_LIFT_DAYS = 30
RULE_DEMOTION_RUN_STATUS = "rule_demotions"

# B14.7: description -> code lookup from each hospital's own price file
CODE_LOOKUP_MIN_SIMILARITY = 0.9
DESCRIPTION_ABBREVIATIONS = {
    "W/O": "WITHOUT", "W/": "WITH", "CNTRST": "CONTRAST", "CONT": "CONTRAST", "XR": "XRAY", "X-RAY": "XRAY",
    "CT": "CT", "MRI": "MRI", "INJ": "INJECTION", "IV": "IV", "ABD": "ABDOMEN", "EXT": "EXTREMITY", "LT": "LEFT",
    "RT": "RIGHT", "BILAT": "BILATERAL", "PROC": "PROCEDURE", "EVAL": "EVALUATION", "SVC": "SERVICE",
}
HCAI_CHARGEMASTER_PAGE = "https://hcai.ca.gov/data-and-reports/cost-transparency/hospital-chargemasters/"
HCAI_NAME_MATCH_MIN = 0.8
HOSPITAL_FIXES_SECONDS = 600
# Public data behind prices, grades, financial help and denial rates: {name: (url, year)}. The bill checks list their own.
OTHER_PUBLIC_SOURCES = {
    "CMS hospital outpatient rates (OPPS)": ("https://www.cms.gov/medicare/payment/prospective-payment-systems/hospital-outpatient", 2026),
    "CMS ZIP code to Medicare locality file": ("https://www.cms.gov/medicare/payment/fee-schedules", 2027),
    "CMS Clinical Laboratory Fee Schedule": ("https://www.cms.gov/medicare/payment/fee-schedules/clinical-laboratory-fee-schedule-clfs", 2026),
    "HHS poverty guidelines": ("https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines", 2026),
    "CMS HealthCare.gov plan data on denied claims": ("https://www.cms.gov/marketplace/resources/data/public-use-files", None),
    "CMS hospital directory": ("https://data.cms.gov/provider-data/dataset/xubh-q36u", None),
    "Census ZIP code areas": ("https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html", None),
}
HOSPITAL_MATCH_MIN = 0.6  # a bill's provider name against hospitals in the same state
HOSPITAL_MATCH_MIN_NO_STATE = 0.85  # anywhere in the country
HOSPITAL_MATCH_FAR_MILES = 60  # beyond this from the patient's ZIP, only a nearly exact name counts
HOSPITAL_MATCH_FAR_MIN = 0.93
SCAN_JOIN_SECONDS = 90  # a repeated scan waits this long for the first one's answer; the app gives up at 120
SCAN_JOIN_POLL_SECONDS = 1
SCAN_ABANDONED_MINUTES = 15  # a read another server process started and never finished
SCAN_ID_KEEP_DAYS = 30  # the app keeps an unread bill for a week
SCANS_AT_ONCE = 6  # bill reads running side by side; the rest wait their turn
AI_READ_TIMEOUT_SECONDS = 120

# B14.9: insurer rates learned from bill + EOB pairs
MRF_MATCH_TOLERANCE_PCT = 10
MRF_RELIABILITY_MIN_MATCH_SHARE = 0.5
MRF_TRUTH_RUN_STATUS = "mrf_truth_check"
EOB_OBSERVATION_CONFIDENCE_PHOTO = 0.8
EOB_OBSERVATION_CONFIDENCE_TEXT = 1.0

# B14.8: digital documents first
INBOUND_MAX_PER_DAY = 20
INBOUND_NOTE_DAYS = 14  # how long the app says what became of an emailed bill
INBOUND_DOMAIN = "billkarma.app"
MAX_TEXT_LAYER_CHARS = 60000
TEXT_LAYER_FIX_MAX_DIGIT_DIFFS = 2
HEALTH_RECORDS_ENABLED = False
INPUT_KINDS = ("photo", "pdf_text", "pdf_image", "email")
UPLOAD_MIME_TYPES = {
    "image/jpeg", "image/png", "image/gif", "image/webp",
    "image/heic", "image/heif", "image/tiff", "image/bmp",
    "application/pdf",
}

# B16.6: deploy gate on the rule benchmark, in percentage points
RULE_GATE_MAX_DROP_PCT = 2
RULE_GATE_TIMEOUT_SECONDS = 300

CHARGEMASTER_POST_MAX_ROWS = 5000

# Free tool: nonprofit hospital collection timeline under IRS 501(r).
# Day counts run from the first billing statement after discharge.
FA_501R_ECA_WAIT_DAYS = 120  # 26 CFR 1.501(r)-6(b): no extraordinary collection actions before this
FA_501R_APPLICATION_PERIOD_DAYS = 240  # 26 CFR 1.501(r)-1(b)(3): end of the application period
FA_501R_ECA_SOURCE_URL = "https://www.ecfr.gov/current/title-26/section-1.501(r)-6"
FA_501R_APPLICATION_PERIOD_SOURCE_URL = "https://www.ecfr.gov/current/title-26/section-1.501(r)-1#p-1.501(r)-1(b)(3)"

# Free tool: Medicaid retroactive coverage window, counted in whole months before the application month.
MEDICAID_RETRO_MONTHS = 3  # 42 CFR 435.915(a)
MEDICAID_RETRO_SOURCE_URL = "https://www.ecfr.gov/current/title-42/section-435.915"
MEDICAID_RETRO_CHANGE_DATE = "2027-01-01"  # applies to applications filed on or after this date
MEDICAID_RETRO_MONTHS_EXPANSION_ADULT = 1  # P.L. 119-21 sec. 71112
MEDICAID_RETRO_MONTHS_OTHER = 2  # P.L. 119-21 sec. 71112
MEDICAID_RETRO_LAW_URL = "https://www.congress.gov/bill/119th-congress/house-bill/1/text"
MEDICAID_RETRO_CMS_BULLETIN_URL = "https://www.medicaid.gov/federal-policy-guidance/downloads/cib11182025.pdf"

# San Diego County hospitals' standard-charges files, as listed in each system's /cms-hpt.txt on 2026-11-27.
# Each entry: CMS certification number, a phrase the CMS hospital name must contain, the file URL.
SAN_DIEGO_PRICE_FILES = (
    ("050077", "SCRIPPS MERCY", "https://apps.scripps.org/pricetransparency/951684089_Scripps-Mercy-Hospital-San-Diego_standardcharges.csv"),
    ("050324", "LA JOLLA", "https://apps.scripps.org/pricetransparency/951684089_Scripps-Memorial-Hospital-La-Jolla_standardcharges.csv"),
    ("050100", "SHARP MEMORIAL", "https://downloads.ctfassets.net/pxcfulgsd9e2/7kOO19WgXRFqOFfWyPsSCE/1dd67ee60fbf2a34d729812c39abb1fe/95-3782169_sharp-memorial-hospital_standardcharges.csv"),
    ("050026", "GROSSMONT", "https://downloads.ctfassets.net/pxcfulgsd9e2/pDe4LFVvP8fh5nOJd8Zji/71b0885eb86902c17aee42e048ea796b/33-0449527_grossmont-hospital-corporation_standardcharges.csv"),
    ("050222", "SHARP CHULA VISTA", "https://downloads.ctfassets.net/pxcfulgsd9e2/D4fRN51N03oyjM0c54C1U/cbd502f0357445b1fc46bdeaac647efc/95-2367304_sharp-chula-vista-medical-center_standardcharges.csv"),
)
ER_VISIT_CODES = ("99281", "99282", "99283", "99284", "99285")
# Hospitals file several charge lines under one ER visit code (seen in the Scripps and Sharp files: "HC ER Level V Trauma",
# "HC ER TYPE CRITICAL LT 30MIN", "HC ER LWBS W/TESTS PROVIDED"). Lines with these words are not the plain visit charge.
ER_SPECIAL_LINE_WORDS = ("TRAUMA", "CRITICAL", "LWBS")
ER_GRADE_CODE = "99285"  # a hospital's file is only loaded if it lists a gross charge for this code
PRICE_FILE_MAX_BYTES = 3 * 1024**3
PRICE_FILE_TIMEOUT_SECONDS = 120
PRICE_FILE_USER_AGENT = "BillKarma data loader (billkarma.app)"
LOCATION_MISMATCH_LOG_LIMIT = 40
PUBLISHED_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "published")
PRICE_LIST_LOWEST_SHOWN = 10
# The lines people see most on a hospital bill, in the order a visit bills them (/chargemaster/)
COMMON_BILL_LINES = ("99284", "36415", "80053", "85025", "81001", "71046", "93005", "96360", "96374", "12001")
PRICE_LIST_NEAR_SHOWN = 15
PRICE_LIST_RADIUS_MILES = 60
PRICE_LIST_NEARBY_HOSPITALS = 5
CITY_PRICE_RADIUS_MILES = 25  # hospitals this close to a city's middle count as near it
STATE_PRICE_MIN_SERVICES = 50  # a state is ranked when enough of its hospitals price this many services
# 45 CFR 180.30(b): these are deemed to comply with the price-posting rule without posting anything. CMS ownership labels.
PRICE_POSTING_EXEMPT_OWNERS = {"Veterans Health Administration", "Department of Defense", "Government - Federal", "Tribal"}
PUBLISHED_PRICES_YEAR = 2026  # the year the prices in data/published were read
CMS_HPT_MAX_BYTES = 1_000_000  # cms-hpt.txt is a few kilobytes; anything larger is not that file
PRICE_LOAD_MAX_TARGETS = 25  # hospitals per POST /ops/load-hospital-prices

# Hospital locations (hospital_locations.py)
NPI_REGISTRY_URL = "https://npiregistry.cms.hhs.gov/api/"
NPI_REGISTRY_TIMEOUT_SECONDS = 20
NPI_REGISTRY_PAUSE_SECONDS = 0.1  # between lookups, to stay polite to the registry

# The app's Appeals tab: insurance denials. Off until the app ships with it and a lawyer has read the letter.
APP_APPEALS_ENABLED = os.getenv("APP_APPEALS_ENABLED", "0") == "1"
APPEAL_SCANS_PER_DAY = 10  # per device: each read costs an AI call
APPEAL_MAX_PAGES_PER_UPLOAD = 8
APPEAL_MAX_FILES = 24  # per appeal
APPEAL_FILE_UPLOADS_PER_HOUR = 20  # per device
APPEAL_PAGE_MAX_SIDE = 2200  # pixels; enough to print a letter page sharply
APPEAL_PAGE_MAX_PIXELS = 60_000_000  # anything bigger isn't a phone photo of a page
UNPAID_RECORD_DAYS = 30  # an unpaid concierge case or an unmailed debt letter is deleted after this
APPEAL_KEEP_FILES_DAYS = 400  # long enough for an external review after a final no
# A mailed appeal can carry its evidence. Lob moves letters over 6 sheets to a flat envelope and charges per extra sheet.
APPEAL_MAIL_MAX_PAGES = 16
APPEAL_MAIL_LARGE_FROM_PAGES = 7
APPEAL_MAIL_LARGE_PRICE_CENTS = int(os.getenv("APPEAL_MAIL_LARGE_PRICE_CENTS", "1999"))


# ── Web appeals (/appeals/) ──
# The letter alone, or everything done for you: the letter, mailed certified or faxed, the hold-my-bill
# note, the next-level letter if they say no again, and email reminders.
WEB_APPEAL_LETTER_CENTS = int(os.getenv("WEB_APPEAL_LETTER_CENTS", "1999"))
WEB_APPEAL_ALL_IN_CENTS = int(os.getenv("WEB_APPEAL_ALL_IN_CENTS", "4900"))
WEB_APPEAL_COOKIE = "bk_appeals"
WEB_APPEAL_COOKIE_DAYS = 400
WEB_APPEAL_PRIVATE_COOKIE = "bk_appeal_private"  # the name and IDs read from the letter, encrypted, for one day
WEB_APPEAL_SCANS_PER_IP_PER_DAY = int(os.getenv("WEB_APPEAL_SCANS_PER_IP_PER_DAY", "6"))
WEB_APPEAL_MAX_FILES = 10
WEB_APPEAL_NUDGE_AFTER_DAYS = 2  # one email to someone who saw their result and gave an email but didn't buy
WEB_APPEAL_REMIND_DAYS_BEFORE = (14, 3)
WEB_APPEAL_LINK_DAYS = 60  # the emailed link that opens a paid web appeal on another device
