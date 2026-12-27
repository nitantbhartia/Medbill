import sqlite3
import os
import threading
from contextlib import contextmanager

import config

_connection = None
_local = threading.local()
BUSY_TIMEOUT_SECONDS = 30


def _connect(path: str) -> sqlite3.Connection:
    connection = sqlite3.connect(path, check_same_thread=False, timeout=BUSY_TIMEOUT_SECONDS)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA foreign_keys=ON")
    return connection


def get_connection() -> sqlite3.Connection:
    """One connection per thread. Threads used to share a single connection, so one thread's commit could end another
    thread's transaction ("cannot commit - no transaction is active"). An in-memory database (tests) must stay shared."""
    global _connection
    if config.DB_PATH == ":memory:":
        if _connection is None:
            _connection = _connect(":memory:")
        return _connection
    connection = getattr(_local, "connection", None)
    if connection is None or getattr(_local, "path", None) != config.DB_PATH:
        db_dir = os.path.dirname(config.DB_PATH)
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)
        connection = _local.connection = _connect(config.DB_PATH)
        _local.path = config.DB_PATH
    return connection


@contextmanager
def get_db():
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise


def init_db():
    with get_db() as db:
        db.executescript(SCHEMA)
        _run_migrations(db)


def _run_migrations(db):
    """Add columns that may be missing from older databases."""
    def ensure_columns(table_name: str, required: dict[str, str]) -> None:
        existing_cols = {row[1] for row in db.execute(f"PRAGMA table_info({table_name})").fetchall()}
        for col, col_type in required.items():
            if col not in existing_cols:
                db.execute(f"ALTER TABLE {table_name} ADD COLUMN {col} {col_type}")

    ensure_columns("device_appeals", {"source": "TEXT", "billing_hold_asked_on": "DATE",
                                      # Web appeals: the plan bought, the payment, and an email the person gave for reminders.
                                      "web_plan": "TEXT", "web_session_id": "TEXT", "web_payment_intent": "TEXT",
                                      "web_email": "TEXT", "web_email_token": "TEXT", "web_emails_sent": "TEXT",
                                      # "es" when started from the Spanish page: its English pages link the Spanish guide to them.
                                      "lang": "TEXT",
                                      # The browser key, encrypted, from checkout until the email with the link back goes out.
                                      "web_link": "TEXT"})
    # The partner code (config.PARTNER_REF_PATTERN) that sent a web appeal, for /ops/partners. Nothing else about the referral.
    ensure_columns("device_appeals", {"referral_code": "TEXT", "from_bill_id": "INTEGER"})
    # After the insurer answers: a partial yes, a request for information, a second appeal, and outside review (appeal_outcomes.py).
    ensure_columns("device_appeals", {
        "plan_funding": "TEXT", "rounds_json": "TEXT", "another_appeal": "TEXT", "next_level_printed": "DATE",
        "approved_part": "TEXT", "remaining_part": "TEXT", "amount_remaining": "REAL", "remaining_closed_on": "DATE",
        "info_items_json": "TEXT", "info_due": "DATE", "info_sent_on": "DATE",
        "review_accepted_on": "DATE", "review_refused_on": "DATE", "review_refused_reason": "TEXT", "review_decision": "TEXT",
        "review_decided_on": "DATE", "review_amount": "REAL", "review_act_by": "DATE"})
    ensure_columns("appeal_events", {"before_json": "TEXT"})  # what the entry replaced, so it can be undone
    # "hold" waits and connects the patient; "address" asks the billing office for its dispute address first.
    ensure_columns("billing_address_reports", {"reporter": "TEXT"})
    ensure_columns("settlement_results", {"trusted": "INTEGER NOT NULL DEFAULT 0"})
    ensure_columns("assistance_decisions", {"device_id": "TEXT", "trusted": "INTEGER NOT NULL DEFAULT 0"})
    ensure_columns("hold_calls", {"purpose": "TEXT NOT NULL DEFAULT 'hold'", "found_address": "TEXT", "asks": "INTEGER NOT NULL DEFAULT 0",
                                  # Which allowance the call used, so only a purchased one is given back when it fails.
                                  "allowance": "TEXT"})
    ensure_columns("mail_orders", {"sandbox": "INTEGER NOT NULL DEFAULT 0"})
    ensure_columns("mail_credits", {"sandbox": "INTEGER NOT NULL DEFAULT 0"})
    ensure_columns("mail_orders", {"channel": "TEXT NOT NULL DEFAULT 'mail'", "fax_id": "TEXT",
                                   # Paid as part of a web appeal's all-in plan: a failure refunds only this part.
                                   "prepaid": "INTEGER NOT NULL DEFAULT 0"})
    existing = {row[1] for row in db.execute("PRAGMA table_info(bills)").fetchall()}
    if "zip_code" not in existing:
        db.execute("ALTER TABLE bills ADD COLUMN zip_code TEXT")
    ensure_columns(
        "findings",
        {
            "rule_id": "TEXT",
            "confidence": "TEXT",
            "evidence_source": "TEXT",
            "evidence_json": "TEXT",
        },
    )
    ensure_columns("hospitals", {"lat": "REAL", "lon": "REAL", "mrf_reliability": "TEXT", "phone_checked_at": "TIMESTAMP"})
    # ZIPs stored as numbers ("34655.0") or without their leading zero ("7030") read wrong and match nothing.
    db.execute("UPDATE hospitals SET zip = substr(zip, 1, instr(zip, '.') - 1) WHERE zip GLOB '[0-9][0-9][0-9]*.0*'")
    zero_states = "('CT', 'MA', 'ME', 'NH', 'NJ', 'RI', 'VT', 'PR', 'VI')"
    # A leading zero only belongs to the Northeast and the islands; elsewhere a 4-digit ZIP lost a digit, and the
    # NPI registry pass (npi_phones) puts the right one back.
    db.execute(f"UPDATE hospitals SET zip = substr(zip, 2) WHERE zip GLOB '0[0-9][0-9][0-9][0-9]' AND UPPER(state) NOT IN {zero_states} "
               "AND UPPER(state) != 'NY'")
    db.execute(f"UPDATE hospitals SET zip = substr('00' || zip, -5) WHERE (zip GLOB '[0-9][0-9][0-9]' OR zip GLOB '[0-9][0-9][0-9][0-9]') "
               f"AND UPPER(state) IN {zero_states}")
    db.execute("UPDATE hospitals SET zip = substr(zip, 1, 5) || '-' || substr(zip, 6) WHERE zip GLOB '[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]'")
    ensure_columns("mobile_devices", {"account_id": "INTEGER", "data_improvement": "INTEGER DEFAULT 0", "inbound_token": "TEXT"})
    db.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_mobile_devices_inbound ON mobile_devices(inbound_token)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_mobile_devices_account ON mobile_devices(account_id)")
    ensure_columns("bills", {"referral_code": "TEXT", "insurer_name": "TEXT", "rules_version": "TEXT", "dataset_versions": "TEXT", "input_kind": "TEXT",
                             "document_type": "TEXT", "insurer_discounted": "INTEGER"})
    ensure_columns("dispute_outcomes", {"verified": "INTEGER DEFAULT 0", "evidence_upload_id": "TEXT",
                                        "rule_ids": "TEXT", "facility_id": "TEXT",
                                        "rejected_rule_ids": "TEXT", "reason_category": "TEXT"})
    ensure_columns("mobile_entitlements", {"reward_plus_until": "TIMESTAMP"})
    ensure_columns("mail_orders", {"chargeback_at": "TIMESTAMP", "appeal_id": "INTEGER", "attachments_json": "TEXT", "pages": "INTEGER"})
    db.execute("CREATE INDEX IF NOT EXISTS idx_mail_orders_appeal ON mail_orders(appeal_id)")
    # Following a letter (mail_letters.py): when each step happened, what the other side said, and the date on their letter.
    # `topic` is "settlement" for an offer to a debt collector; `replaces` is the public_id of the letter this one is sent instead of.
    ensure_columns("mail_orders", {"printing_at": "TIMESTAMP", "in_transit_at": "TIMESTAMP", "delivered_at": "TIMESTAMP", "returned_at": "TIMESTAMP",
                                   "topic": "TEXT", "replaces": "TEXT", "answer": "TEXT", "answered_on": "DATE", "answer_due_on": "DATE"})
    db.execute("CREATE INDEX IF NOT EXISTS idx_mail_orders_replaces ON mail_orders(replaces)")
    ensure_columns("settlement_results", {"mail_order_id": "INTEGER"})
    ensure_columns("line_items", {"needs_confirm": "INTEGER DEFAULT 0", "issue_kind": "TEXT", "issue_field": "TEXT", "modifiers": "TEXT",
                                  "code_source": "TEXT", "issue_choices": "TEXT", "patient_share_estimated": "INTEGER DEFAULT 0",
                                  "page": "INTEGER", "box": "TEXT"})
    ensure_columns("bills", {
        "eob_patient_owes": "REAL", "eob_date": "TEXT", "eob_status": "TEXT",
        "billing_phone": "TEXT", "billing_email": "TEXT", "billing_address": "TEXT", "account_number": "TEXT",
        "sent_at": "TIMESTAMP", "sent_channel": "TEXT",
    })
    ensure_columns("bills", {"eob_denial_code": "TEXT", "eob_denial_service": "TEXT", "eob_denial_cpt": "TEXT",
                             "eob_denial_amount": "REAL", "eob_denial_date": "TEXT"})
    db.execute("CREATE INDEX IF NOT EXISTS idx_bills_referral ON bills(referral_code, created_at)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_device_appeals_referral ON device_appeals(referral_code, created_at)")
    ensure_columns(
        "billing_metrics",
        {
            "ungraded_reason": "TEXT",
            "grade_confidence": "TEXT",
        },
    )
    ensure_columns(
        "hospitals",
        {
            "facility_type": "TEXT",
            "accepts_medicare": "INTEGER",
            "accepts_medicaid": "INTEGER",
            "is_hospital_owned": "INTEGER DEFAULT 0",
        },
    )

    # ZIP code centroid coordinates (for procedure hospital finder)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS zip_latlon (
            zip TEXT PRIMARY KEY,
            lat REAL NOT NULL,
            lon REAL NOT NULL,
            state TEXT,
            city TEXT
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_zip_latlon_state ON zip_latlon(state)")

    # Geo mapping table (for ZIP -> Medicare locality/region)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS zip_locality_map (
            zip_prefix TEXT PRIMARY KEY,
            locality TEXT,
            state TEXT,
            region TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute(
        "CREATE INDEX IF NOT EXISTS idx_zip_locality_state ON zip_locality_map(state)"
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS consent_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER REFERENCES users(id),
            bill_id INTEGER REFERENCES bills(id),
            consent_type TEXT NOT NULL,
            consent_version TEXT NOT NULL,
            ip_address TEXT,
            user_agent TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER REFERENCES users(id),
            bill_id INTEGER REFERENCES bills(id),
            action TEXT NOT NULL,
            resource_type TEXT NOT NULL,
            resource_id TEXT,
            metadata TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_audit_bill ON audit_logs(bill_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_consent_bill ON consent_logs(bill_id)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hospital_directory (
            facility_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT,
            city TEXT,
            state TEXT,
            state_slug TEXT,
            zip TEXT,
            county TEXT,
            phone TEXT,
            hospital_type TEXT,
            ownership TEXT,
            emergency_services TEXT,
            overall_rating INTEGER,
            bed_count INTEGER,
            teaching_status TEXT,
            system_affiliation TEXT,
            slug TEXT,
            last_updated DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_hospital_directory_slug ON hospital_directory(state_slug, slug)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_hospital_directory_state ON hospital_directory(state_slug)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hospital_quality (
            facility_id TEXT PRIMARY KEY REFERENCES hospital_directory(facility_id),
            hcahps_summary TEXT,
            patient_experience_score REAL,
            readmission_score REAL,
            mortality_score REAL,
            updated_at DATE
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hospital_financials (
            facility_id TEXT PRIMARY KEY REFERENCES hospital_directory(facility_id),
            total_charges REAL,
            total_revenue REAL,
            cost_to_charge_ratio REAL,
            charity_care_amount REAL,
            charity_care_pct REAL,
            nonprofit_status INTEGER,
            has_financial_assistance_policy INTEGER,
            financial_assistance_url TEXT,
            irs_990_url TEXT,
            updated_at DATE
        )
        """
    )
    ensure_columns(
        "hospital_financials",
        {
            "net_patient_revenue": "REAL",
            "charity_care_charges": "REAL",
            "charity_care_costs": "REAL",
            "charity_care_pct_revenue": "REAL",
            "bad_debt": "REAL",
            "operating_margin": "REAL",
            "has_financial_assistance": "INTEGER",
            "fa_income_threshold": "TEXT",
            "fa_application_url": "TEXT",
            "ein": "TEXT",
            "cost_report_year": "INTEGER",
        },
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hospital_procedure_prices (
            facility_id TEXT REFERENCES hospital_directory(facility_id),
            cpt_code TEXT,
            description TEXT,
            gross_charge REAL,
            cash_price REAL,
            medicare_rate REAL,
            avg_negotiated_rate REAL,
            min_negotiated_rate REAL,
            max_negotiated_rate REAL,
            state_avg_rate REAL,
            last_updated DATE,
            PRIMARY KEY (facility_id, cpt_code)
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_hospital_prices_facility ON hospital_procedure_prices(facility_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_hospital_prices_cpt ON hospital_procedure_prices(cpt_code)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hospitals (
            facility_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT,
            city TEXT NOT NULL,
            state TEXT NOT NULL,
            zip TEXT,
            county TEXT,
            phone TEXT,
            hospital_type TEXT,
            ownership TEXT,
            is_nonprofit INTEGER,
            emergency_services INTEGER,
            bed_count INTEGER,
            teaching_status TEXT,
            system_affiliation TEXT,
            cms_star_rating INTEGER,
            slug TEXT NOT NULL,
            state_slug TEXT NOT NULL,
            city_slug TEXT NOT NULL,
            cms_data_updated DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_hospitals_slug_scope ON hospitals(state_slug, city_slug, slug)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_hospitals_state ON hospitals(state)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_hospitals_city_state ON hospitals(city, state)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hcahps_scores (
            facility_id TEXT PRIMARY KEY REFERENCES hospitals(facility_id),
            overall_rating_pct_9_10 REAL,
            overall_rating_pct_7_8 REAL,
            overall_rating_pct_1_6 REAL,
            recommend_yes REAL,
            doctor_communication_top REAL,
            nurse_communication_top REAL,
            staff_responsiveness_top REAL,
            medicine_communication_top REAL,
            discharge_info_top REAL,
            care_transition_top REAL,
            hospital_cleanliness_top REAL,
            hospital_quietness_top REAL,
            survey_response_count INTEGER,
            survey_period TEXT,
            data_updated DATE
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS transparency_files (
            facility_id TEXT PRIMARY KEY REFERENCES hospitals(facility_id),
            file_url TEXT,
            file_format TEXT,
            file_size_mb REAL,
            has_standard_codes INTEGER,
            parse_status TEXT,
            row_count INTEGER,
            procedures_extracted INTEGER,
            last_downloaded DATE,
            last_parsed DATE,
            parse_notes TEXT
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_transparency_status ON transparency_files(parse_status)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS transparency_parse_results (
            facility_id TEXT PRIMARY KEY,
            facility_type TEXT NOT NULL DEFAULT 'hospital',
            file_url TEXT,
            file_format TEXT,
            file_size_mb REAL,
            has_standard_codes INTEGER,
            parse_status TEXT,
            row_count INTEGER,
            procedures_extracted INTEGER,
            last_downloaded DATE,
            last_parsed DATE,
            parse_notes TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute(
        "CREATE INDEX IF NOT EXISTS idx_parse_results_type_status ON transparency_parse_results(facility_type, parse_status)"
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hospital_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            facility_id TEXT REFERENCES hospitals(facility_id),
            cpt_code TEXT NOT NULL,
            description TEXT,
            gross_charge REAL,
            cash_price REAL,
            min_negotiated_rate REAL,
            max_negotiated_rate REAL,
            avg_negotiated_rate REAL,
            medicare_rate REAL,
            markup_vs_medicare REAL,
            data_year INTEGER,
            UNIQUE(facility_id, cpt_code, data_year)
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_hospital_prices2_facility ON hospital_prices(facility_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_hospital_prices2_cpt ON hospital_prices(cpt_code)")
    ensure_columns(
        "hospital_prices",
        {
            "facility_type": "TEXT",
            "medicare_benchmark_type": "TEXT",
            "medicare_benchmark_rate": "REAL",
            "source_url": "TEXT",
            "source_updated_on": "DATE",
            "set_aside_gross": "REAL",
            "set_aside_cash": "REAL",
        },
    )
    db.execute(
        "CREATE INDEX IF NOT EXISTS idx_proc_prices_facility_type ON hospital_prices(facility_type, cpt_code)"
    )
    db.execute("UPDATE hospital_prices SET facility_type = 'hospital' WHERE facility_type IS NULL OR TRIM(facility_type) = ''")
    db.execute(
        """
        UPDATE hospital_prices
        SET medicare_benchmark_type = COALESCE(medicare_benchmark_type, 'opps'),
            medicare_benchmark_rate = COALESCE(medicare_benchmark_rate, medicare_rate)
        WHERE facility_type = 'hospital'
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS procedure_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            facility_id TEXT NOT NULL,
            cpt_code TEXT NOT NULL,
            description TEXT,
            gross_charge REAL,
            cash_price REAL,
            min_negotiated_rate REAL,
            max_negotiated_rate REAL,
            avg_negotiated_rate REAL,
            medicare_rate REAL,
            markup_vs_medicare REAL,
            data_year INTEGER,
            facility_type TEXT,
            medicare_benchmark_type TEXT,
            medicare_benchmark_rate REAL,
            UNIQUE(facility_id, cpt_code, data_year)
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_proc_prices_facility ON procedure_prices(facility_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_proc_prices_cpt ON procedure_prices(cpt_code)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_proc_prices_type_cpt ON procedure_prices(facility_type, cpt_code)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS billing_metrics (
            facility_id TEXT PRIMARY KEY REFERENCES hospitals(facility_id),
            avg_markup_vs_medicare REAL,
            median_markup_vs_medicare REAL,
            max_markup_vs_medicare REAL,
            procedures_compared INTEGER,
            cash_discount_avg_pct REAL,
            billing_grade TEXT,
            ungraded_reason TEXT,
            grade_confidence TEXT,
            state_rank INTEGER,
            national_percentile INTEGER,
            computed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS benchmark_averages (
            scope TEXT NOT NULL,
            cpt_code TEXT NOT NULL,
            avg_gross_charge REAL,
            avg_cash_price REAL,
            avg_markup_vs_medicare REAL,
            hospital_count INTEGER,
            computed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (scope, cpt_code)
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_benchmark_scope ON benchmark_averages(scope)")

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS facilities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            facility_id TEXT UNIQUE,
            name TEXT NOT NULL,
            address TEXT,
            city TEXT,
            state TEXT,
            state_slug TEXT,
            city_slug TEXT,
            zip TEXT,
            county TEXT,
            phone TEXT,
            facility_type TEXT NOT NULL DEFAULT 'hospital',
            ownership_type TEXT,
            ownership_subtype TEXT,
            ownership_code TEXT,
            accepts_medicare INTEGER,
            accepts_medicaid INTEGER,
            is_hospital_owned INTEGER DEFAULT 0,
            parent_hospital_id INTEGER REFERENCES facilities(id),
            parent_system TEXT,
            system_affiliation TEXT,
            asc_specialties TEXT,
            imaging_modalities TEXT,
            lat REAL,
            lon REAL,
            slug TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            CHECK (facility_type IN ('hospital', 'asc', 'imaging_center', 'urgent_care', 'lab'))
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_facilities_type ON facilities(facility_type)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_facilities_type_state ON facilities(facility_type, state)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_facilities_location ON facilities(state_slug, city_slug, slug)")

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS asc_medicare_rates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cpt_code TEXT NOT NULL,
            description TEXT,
            medicare_asc_rate REAL,
            effective_year INTEGER,
            is_covered_asc_procedure INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_asc_rates_cpt ON asc_medicare_rates(cpt_code, effective_year)")

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS facility_billing_metrics (
            facility_id TEXT PRIMARY KEY,
            facility_type TEXT NOT NULL,
            avg_markup REAL,
            median_markup REAL,
            max_markup REAL,
            procedures_compared INTEGER,
            billing_grade TEXT,
            benchmark_type TEXT,
            computed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_facility_metrics_type ON facility_billing_metrics(facility_type)")
    db.execute(
        """
        INSERT OR IGNORE INTO facility_billing_metrics (
            facility_id, facility_type, avg_markup, median_markup, max_markup,
            procedures_compared, billing_grade, benchmark_type, computed_at
        )
        SELECT
            bm.facility_id,
            'hospital',
            bm.avg_markup_vs_medicare,
            bm.median_markup_vs_medicare,
            bm.max_markup_vs_medicare,
            bm.procedures_compared,
            bm.billing_grade,
            'opps',
            bm.computed_at
        FROM billing_metrics bm
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hospital_content (
            facility_id TEXT PRIMARY KEY REFERENCES hospitals(facility_id),
            dispute_tips TEXT,
            meta_description TEXT,
            structured_data_json TEXT,
            generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            model_used TEXT
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS data_refresh_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            refresh_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            records_updated INTEGER,
            status TEXT,
            notes TEXT
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS price_observations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_type TEXT NOT NULL,              -- mrf | user_bill | public_extract
            source_ref TEXT NOT NULL,               -- stable source key to dedupe reloads
            code_type TEXT NOT NULL DEFAULT 'CPT',
            code TEXT NOT NULL,
            facility_id TEXT,
            payer TEXT,
            plan_name TEXT,
            place_of_service TEXT,
            geo_zip5 TEXT,
            geo_city TEXT,
            geo_state TEXT,
            billed_amount REAL,
            allowed_amount REAL,
            cash_price REAL,
            gross_charge REAL,
            medicare_rate REAL,
            event_date DATE,
            effective_year INTEGER,
            confidence REAL DEFAULT 0.5,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(source_type, source_ref)
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_price_obs_code ON price_observations(code)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_price_obs_geo_zip ON price_observations(geo_zip5)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_price_obs_geo_state ON price_observations(geo_state)")
    ensure_columns("price_observations", {
        "negotiated_rate": "REAL", "median_allowed": "REAL", "p10_allowed": "REAL", "p90_allowed": "REAL",
        "source_url": "TEXT", "file_updated": "DATE", "parsed_at": "TIMESTAMP",
    })
    db.execute("CREATE INDEX IF NOT EXISTS idx_price_obs_facility_code ON price_observations(facility_id, code)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_price_obs_source ON price_observations(source_type)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS fair_price_bands (
            geo_scope TEXT NOT NULL,                -- zip | city | state | national
            geo_value TEXT NOT NULL,                -- zip: 33101, city: MIAMI|FL, state: FL, national: US
            code_type TEXT NOT NULL DEFAULT 'CPT',
            code TEXT NOT NULL,
            sample_size INTEGER NOT NULL,
            p25 REAL,
            p50 REAL,
            p75 REAL,
            p90 REAL,
            confidence_mean REAL,
            method TEXT NOT NULL DEFAULT 'no_api_v1',
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (geo_scope, geo_value, code_type, code, method)
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_fair_bands_code ON fair_price_bands(code)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_fair_bands_geo ON fair_price_bands(geo_scope, geo_value)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS data_source_crosswalk (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_name TEXT NOT NULL,
            source_entity_id TEXT NOT NULL,
            facility_id TEXT NOT NULL,
            match_method TEXT,
            match_confidence REAL,
            last_verified_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(source_name, source_entity_id)
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_crosswalk_facility ON data_source_crosswalk(facility_id)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS data_quality_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT NOT NULL,
            coverage_json TEXT,
            checks_json TEXT,
            notes TEXT
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_quality_runs_date ON data_quality_runs(run_date)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS dispute_claims (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bill_id INTEGER NOT NULL REFERENCES bills(id),
            user_id INTEGER REFERENCES users(id),
            current_status TEXT NOT NULL DEFAULT 'drafted',
            channel TEXT DEFAULT 'provider_billing',
            assignee TEXT,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_dispute_claims_bill ON dispute_claims(bill_id)")
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS dispute_claim_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            claim_id INTEGER NOT NULL REFERENCES dispute_claims(id),
            from_status TEXT,
            to_status TEXT NOT NULL,
            event_note TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_dispute_claim_events_claim ON dispute_claim_events(claim_id)")

    # Enrichment fields — Tier 1 (Phase 1)
    ensure_columns(
        "hospitals",
        {
            "ownership_type": "TEXT",
            "ownership_subtype": "TEXT",
            "ownership_code": "TEXT",
            "hospital_size": "TEXT",
            "patient_experience": "TEXT",
            "quality_measures": "TEXT",
            "cms_stars_last_updated": "DATE",
            "enrichment_last_run": "DATE",
            "enrichment_source": "TEXT",
            "enrichment_match_confidence": "TEXT",
            # Tier 2 (Phase 2)
            "charity_care_pct": "REAL",
            "charity_care_reported": "INTEGER",
            "charity_care_report_year": "INTEGER",
            "compliance_status": "TEXT",
            "compliance_last_checked": "DATE",
            "procedures_in_file": "INTEGER",
            "parent_system": "TEXT",
            "is_pe_owned": "INTEGER DEFAULT 0",
            "pe_firm": "TEXT",
            "pe_acquisition_year": "INTEGER",
            "pe_exit_year": "INTEGER",
        },
    )

    # CMS POS enrichment staging table
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS cms_pos_enrichment (
            ccn TEXT PRIMARY KEY,
            fac_name TEXT,
            st_adr TEXT,
            city_name TEXT,
            state_cd TEXT,
            zip_cd TEXT,
            latitude REAL,
            longitude REAL,
            crtfd_bed_cnt INTEGER,
            gnrl_cntl_type_cd TEXT,
            gnrl_fac_type_cd TEXT,
            orgnl_prtcptn_dt TEXT,
            phne_num TEXT,
            loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_cms_pos_state ON cms_pos_enrichment(state_cd)")

    # Hospitals that couldn't be matched to CMS POS data
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS enrichment_unmatched (
            facility_id TEXT PRIMARY KEY,
            name TEXT,
            city TEXT,
            state TEXT,
            reason TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    # Coordinates validation log
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS coordinates_validation (
            facility_id TEXT PRIMARY KEY,
            name TEXT,
            city TEXT,
            state TEXT,
            latitude REAL,
            longitude REAL,
            issue TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    # PE ownership reference data
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS pe_ownership (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hospital_name TEXT,
            ccn TEXT,
            pe_firm TEXT,
            acquisition_year INTEGER,
            exit_year INTEGER,
            current_parent_system TEXT,
            source_url TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_pe_ownership_ccn ON pe_ownership(ccn)")

    # Enrichment run log
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS enrichment_run_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            hospitals_processed INTEGER,
            ownership_updated INTEGER,
            coordinates_updated INTEGER,
            stars_updated INTEGER,
            ownership_unknown_remaining INTEGER,
            stars_not_rated_remaining INTEGER,
            errors TEXT
        )
        """
    )

    # Enrichment changelog for tracking field changes over time
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS enrichment_changelog (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            facility_id TEXT NOT NULL,
            field_name TEXT NOT NULL,
            old_value TEXT,
            new_value TEXT,
            changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_enrichment_changelog_fid ON enrichment_changelog(facility_id)")

    # Unified facilities mirror with discriminator for cross-facility queries.
    db.execute(
        """
        INSERT INTO facilities (
            facility_id, name, address, city, state, state_slug, city_slug, zip,
            county, phone, facility_type, ownership_type, ownership_subtype, ownership_code,
            accepts_medicare, accepts_medicaid, is_hospital_owned, parent_system,
            system_affiliation, lat, lon, slug, updated_at
        )
        SELECT
            h.facility_id,
            h.name,
            h.address,
            h.city,
            h.state,
            h.state_slug,
            h.city_slug,
            h.zip,
            h.county,
            h.phone,
            'hospital',
            h.ownership_type,
            h.ownership_subtype,
            h.ownership_code,
            1,
            NULL,
            0,
            h.parent_system,
            h.system_affiliation,
            h.lat,
            h.lon,
            h.slug,
            CURRENT_TIMESTAMP
        FROM hospitals h
        WHERE h.facility_id IS NOT NULL
        ON CONFLICT(facility_id) DO UPDATE SET
            name=excluded.name,
            address=excluded.address,
            city=excluded.city,
            state=excluded.state,
            state_slug=excluded.state_slug,
            city_slug=excluded.city_slug,
            zip=excluded.zip,
            county=excluded.county,
            phone=excluded.phone,
            facility_type='hospital',
            ownership_type=COALESCE(excluded.ownership_type, facilities.ownership_type),
            ownership_subtype=COALESCE(excluded.ownership_subtype, facilities.ownership_subtype),
            ownership_code=COALESCE(excluded.ownership_code, facilities.ownership_code),
            accepts_medicare=COALESCE(facilities.accepts_medicare, 1),
            parent_system=COALESCE(excluded.parent_system, facilities.parent_system),
            system_affiliation=COALESCE(excluded.system_affiliation, facilities.system_affiliation),
            lat=COALESCE(excluded.lat, facilities.lat),
            lon=COALESCE(excluded.lon, facilities.lon),
            slug=COALESCE(excluded.slug, facilities.slug),
            updated_at=CURRENT_TIMESTAMP
        """
    )

    # Backward-compatible sync to canonical tables.
    db.execute(
        """
        INSERT OR IGNORE INTO hospitals (
            facility_id, name, address, city, state, zip, county, phone, hospital_type,
            ownership, is_nonprofit, emergency_services, bed_count, teaching_status,
            system_affiliation, cms_star_rating, slug, state_slug, city_slug, cms_data_updated
        )
        SELECT
            facility_id, name, address, COALESCE(city, ''), COALESCE(state, ''), zip, county, phone, hospital_type,
            ownership,
            CASE
                WHEN lower(COALESCE(ownership, '')) LIKE '%nonprofit%' THEN 1
                ELSE 0
            END AS is_nonprofit,
            CASE
                WHEN lower(COALESCE(emergency_services, '')) IN ('yes', 'true', '1') THEN 1
                ELSE 0
            END AS emergency_services,
            bed_count, teaching_status, system_affiliation, overall_rating, slug, state_slug,
            lower(replace(COALESCE(city, ''), ' ', '-')) AS city_slug,
            last_updated
        FROM hospital_directory
        WHERE facility_id IS NOT NULL
        """
    )
    db.execute(
        """
        INSERT OR IGNORE INTO hcahps_scores (
            facility_id, recommend_yes, doctor_communication_top, nurse_communication_top,
            staff_responsiveness_top, medicine_communication_top, discharge_info_top,
            care_transition_top, survey_period, data_updated
        )
        SELECT
            facility_id, patient_experience_score, patient_experience_score, patient_experience_score,
            patient_experience_score, patient_experience_score, patient_experience_score,
            patient_experience_score, NULL, updated_at
        FROM hospital_quality
        WHERE facility_id IS NOT NULL
        """
    )
    db.execute(
        """
        INSERT OR IGNORE INTO hospital_prices (
            facility_id, cpt_code, description, gross_charge, cash_price, min_negotiated_rate,
            max_negotiated_rate, avg_negotiated_rate, medicare_rate, markup_vs_medicare, data_year
        )
        SELECT
            facility_id, cpt_code, description, gross_charge, cash_price, min_negotiated_rate,
            max_negotiated_rate, avg_negotiated_rate, medicare_rate,
            CASE WHEN medicare_rate > 0 AND gross_charge IS NOT NULL THEN gross_charge / medicare_rate ELSE NULL END,
            CAST(substr(COALESCE(last_updated, ''), 1, 4) AS INTEGER)
        FROM hospital_procedure_prices
        WHERE facility_id IS NOT NULL AND cpt_code IS NOT NULL
        """
    )

    # Concierge interest queue (success-fee prompt captures)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS concierge_interest (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            disputed_amount REAL,
            bill_context TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_concierge_created ON concierge_interest(created_at)")

    # Tool suite persistence (SEO tools hub)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS tool_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tool_slug TEXT NOT NULL,
            input_hash TEXT NOT NULL,
            input_json TEXT,
            result_state TEXT,
            result_json TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_tool_runs_slug ON tool_runs(tool_slug)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_tool_runs_created ON tool_runs(created_at)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_tool_runs_hash ON tool_runs(input_hash)")

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS tool_leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            tool_slug TEXT NOT NULL,
            lead_magnet_key TEXT,
            payload_json TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_tool_leads_email ON tool_leads(email)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_tool_leads_slug ON tool_leads(tool_slug)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_tool_leads_created ON tool_leads(created_at)")

    # Additional fields for richer dispute tracking
    ensure_columns(
        "dispute_outcomes",
        {
            "dispute_stage": "TEXT",
            "days_to_resolution": "INTEGER",
        },
    )

    # Debt fighter: generated letters tracking
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS debt_letters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            letter_type TEXT NOT NULL,
            user_email TEXT,
            user_name TEXT,
            collector_name TEXT,
            account_number TEXT,
            amount TEXT,
            state TEXT,
            letter_text TEXT,
            lob_id TEXT,
            tracking_number TEXT,
            stripe_payment_id TEXT,
            status TEXT NOT NULL DEFAULT 'generated',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            sent_at TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_debt_letters_email ON debt_letters(user_email)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_debt_letters_type ON debt_letters(letter_type)")

    # Migrate: add address columns if missing (existing installs)
    for col_def in [
        "user_address TEXT",
        "collector_address TEXT",
        "send_attempts INTEGER DEFAULT 0",
        "last_send_error TEXT",
        "last_send_attempt_at TIMESTAMP",
        "refunded_at TIMESTAMP",
        "owner_token_hash TEXT",
    ]:
        try:
            db.execute(f"ALTER TABLE debt_letters ADD COLUMN {col_def}")
        except Exception:
            pass  # Column already exists

    # Evidence uploads tracking (bill pages, EOB pages, portal screenshots)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS evidence_uploads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bill_id INTEGER NOT NULL REFERENCES bills(id),
            evidence_type TEXT NOT NULL,
            file_index INTEGER DEFAULT 0,
            original_filename TEXT,
            created_at TEXT DEFAULT (datetime('now'))
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_evidence_bill ON evidence_uploads(bill_id)")

    # Autopilot enhancements on dispute_cases
    ensure_columns(
        "dispute_cases",
        {
            "preferred_channels": "TEXT DEFAULT 'email'",
            "strategy_notes": "TEXT DEFAULT '[]'",
            "certified_tracking": "TEXT",
            "complaint_tracking": "TEXT",
            "household_income": "REAL",
            "household_size": "INTEGER",
        },
    )

    # Bill Watch — price alert subscriptions
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS bill_watches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            watch_type TEXT NOT NULL,
            watch_value TEXT NOT NULL,
            zip_code TEXT,
            active INTEGER DEFAULT 1,
            last_notified_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_bill_watches_email ON bill_watches(email)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_bill_watches_active ON bill_watches(active, watch_type)")

    # ── Advocacy Workspace tables ────────────────────────────────────────────
    ensure_columns("users", {"name": "TEXT", "password_hash": "TEXT"})

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS auth_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token TEXT NOT NULL UNIQUE,
            user_id INTEGER NOT NULL REFERENCES users(id),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expires_at TIMESTAMP DEFAULT (datetime('now', '+45 days'))
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_auth_sessions_token ON auth_sessions(token)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_auth_sessions_user ON auth_sessions(user_id)")

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS organizations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            contact_email TEXT NOT NULL,
            org_type TEXT NOT NULL DEFAULT 'nonprofit',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS org_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            org_id INTEGER NOT NULL REFERENCES organizations(id),
            user_id INTEGER REFERENCES users(id),
            invite_email TEXT,
            role TEXT NOT NULL DEFAULT 'advocate',
            invited_by INTEGER REFERENCES users(id),
            status TEXT NOT NULL DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(org_id, user_id)
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_org_members_org ON org_members(org_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_org_members_user ON org_members(user_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_org_members_invite ON org_members(invite_email)")
    # An invite is accepted with the secret link handed to the admin, not by signing up with the invited address.
    ensure_columns("org_members", {"invite_token_hash": "TEXT"})

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS advocacy_cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            org_id INTEGER NOT NULL REFERENCES organizations(id),
            bill_id INTEGER REFERENCES bills(id),
            patient_label TEXT NOT NULL,
            title TEXT,
            assigned_to INTEGER REFERENCES users(id),
            created_by INTEGER NOT NULL REFERENCES users(id),
            status TEXT NOT NULL DEFAULT 'new',
            hospital_name TEXT,
            insurance_carrier TEXT,
            date_of_service DATE,
            bill_amount REAL,
            notes TEXT,
            tags TEXT,
            patient_consent INTEGER DEFAULT 0,
            outcome TEXT,
            outcome_amount REAL,
            reviewed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_advocacy_cases_org ON advocacy_cases(org_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_advocacy_cases_status ON advocacy_cases(status)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_advocacy_cases_assigned ON advocacy_cases(assigned_to)")

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS case_documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id INTEGER NOT NULL REFERENCES advocacy_cases(id),
            doc_type TEXT NOT NULL DEFAULT 'other',
            filename TEXT NOT NULL,
            file_data BLOB NOT NULL,
            mime_type TEXT,
            file_size_bytes INTEGER,
            extraction_status TEXT DEFAULT 'pending',
            extracted_json TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_case_docs_case ON case_documents(case_id)")

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS case_overrides (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id INTEGER NOT NULL REFERENCES advocacy_cases(id),
            field_name TEXT NOT NULL,
            field_value TEXT NOT NULL,
            set_by INTEGER NOT NULL REFERENCES users(id),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(case_id, field_name)
        )
        """
    )

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS case_letters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id INTEGER NOT NULL REFERENCES advocacy_cases(id),
            letter_type TEXT NOT NULL,
            input_fields TEXT,
            content TEXT NOT NULL,
            generated_by INTEGER NOT NULL REFERENCES users(id),
            marked_sent INTEGER DEFAULT 0,
            sent_date DATE,
            reviewed INTEGER DEFAULT 0,
            reviewed_by INTEGER REFERENCES users(id),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_case_letters_case ON case_letters(case_id)")

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS case_notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id INTEGER NOT NULL REFERENCES advocacy_cases(id),
            author_id INTEGER NOT NULL REFERENCES users(id),
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_case_notes_case ON case_notes(case_id)")

    # ── Advocacy v2 tables ───────────────────────────────────────────────

    # Activity timeline (auto-logged case events)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS case_activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id INTEGER NOT NULL REFERENCES advocacy_cases(id),
            user_id INTEGER REFERENCES users(id),
            action TEXT NOT NULL,
            detail TEXT,
            metadata TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_case_activity_case ON case_activity(case_id)")

    # Share links (token-based read-only case access)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS case_share_links (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id INTEGER NOT NULL REFERENCES advocacy_cases(id),
            token TEXT NOT NULL UNIQUE,
            created_by INTEGER NOT NULL REFERENCES users(id),
            label TEXT,
            active INTEGER DEFAULT 1,
            expires_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_share_links_token ON case_share_links(token)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_share_links_case ON case_share_links(case_id)")

    # Letter version history
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS letter_versions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            letter_id INTEGER NOT NULL REFERENCES case_letters(id),
            content TEXT NOT NULL,
            edited_by INTEGER NOT NULL REFERENCES users(id),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_letter_versions_letter ON letter_versions(letter_id)")

    # Deadline tracking columns on advocacy_cases
    ensure_columns(
        "advocacy_cases",
        {
            "appeal_deadline": "DATE",
            "follow_up_date": "DATE",
        },
    )

    # Case templates table
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS case_templates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            org_id INTEGER NOT NULL REFERENCES organizations(id),
            name TEXT NOT NULL,
            template_type TEXT NOT NULL,
            default_fields TEXT NOT NULL,
            created_by INTEGER NOT NULL REFERENCES users(id),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_case_templates_org ON case_templates(org_id)")


SCHEMA = """
-- Users
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    zip_code TEXT,
    state TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Scanned bills
CREATE TABLE IF NOT EXISTS bills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id),
    provider_name TEXT,
    provider_address TEXT,
    bill_date DATE,
    zip_code TEXT,
    total_charged REAL,
    total_patient_owes REAL,
    total_findings INTEGER DEFAULT 0,
    total_potential_savings REAL DEFAULT 0,
    status TEXT DEFAULT 'scanned',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Session-scoped access to bills (no-login ownership model)
CREATE TABLE IF NOT EXISTS bill_access_sessions (
    session_id TEXT NOT NULL,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (session_id, bill_id)
);
CREATE INDEX IF NOT EXISTS idx_bill_access_bill ON bill_access_sessions(bill_id);

-- iOS app: anonymous devices (the bearer token is stored only as a hash), entitlements, funnel events
CREATE TABLE IF NOT EXISTS mobile_devices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL UNIQUE,
    token_hash TEXT NOT NULL UNIQUE,
    platform TEXT NOT NULL DEFAULT 'ios',
    app_version TEXT,
    attribution_source TEXT,
    zip_code TEXT,
    bill_type TEXT,
    amount_band TEXT,
    insurance_status TEXT,
    situations_json TEXT,
    due_band TEXT,
    hospital_facility_id TEXT,
    onboarding_variant TEXT,
    account_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_seen_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS mobile_accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    apple_sub TEXT NOT NULL UNIQUE,
    email TEXT,
    email_is_relay INTEGER NOT NULL DEFAULT 0,
    apple_refresh_token TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS mobile_entitlements (
    device_id TEXT PRIMARY KEY,
    plus_active INTEGER NOT NULL DEFAULT 0,
    plus_expires_at TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS mobile_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    name TEXT NOT NULL,
    props_json TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_mobile_events_name ON mobile_events(name, created_at);
CREATE INDEX IF NOT EXISTS idx_mobile_events_device ON mobile_events(device_id);

-- Extracted line items
CREATE TABLE IF NOT EXISTS hospital_assistance_policies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    facility_id TEXT,
    hospital_name TEXT NOT NULL,
    city TEXT,
    zip TEXT,
    hcai_license TEXT,
    source TEXT NOT NULL,
    source_url TEXT NOT NULL,
    document_sha256 TEXT NOT NULL,
    effective_date TEXT,
    fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    free_care_max_fpl INTEGER,
    discount_max_fpl INTEGER,
    discount_rule TEXT,
    asset_test TEXT,
    presumptive_programs TEXT,
    required_documents TEXT,
    application_deadline TEXT,
    application_form_url TEXT,
    contact_phone TEXT,
    evidence TEXT NOT NULL DEFAULT '{}',
    review_status TEXT NOT NULL DEFAULT 'auto'
);
CREATE INDEX IF NOT EXISTS idx_assistance_policies_facility ON hospital_assistance_policies(facility_id);
CREATE INDEX IF NOT EXISTS idx_assistance_policies_license ON hospital_assistance_policies(hcai_license);

CREATE TABLE IF NOT EXISTS mue_limits (
    code TEXT NOT NULL,
    max_units INTEGER NOT NULL,
    setting TEXT NOT NULL,
    version TEXT NOT NULL,
    effective_date TEXT,
    PRIMARY KEY (code, setting, version)
);
CREATE INDEX IF NOT EXISTS idx_mue_code ON mue_limits(code);
-- CMS prices for drugs (one billing unit, by quarter) and medical equipment (official_price_loader.py). state_fees is
-- {"TX": {"NR": fee, "R": rural fee}}; area_fees is {former bidding area: fee}, for the ZIP codes in equipment_zip_areas.
CREATE TABLE IF NOT EXISTS drug_price_limits (
    code TEXT NOT NULL,
    starts_on TEXT NOT NULL,
    ends_on TEXT NOT NULL,
    description TEXT NOT NULL,
    dosage TEXT NOT NULL,
    payment_limit REAL NOT NULL,
    PRIMARY KEY (code, starts_on)
);
CREATE TABLE IF NOT EXISTS equipment_fees (
    code TEXT NOT NULL,
    modifier TEXT NOT NULL,
    modifier2 TEXT NOT NULL,
    year INTEGER NOT NULL,
    description TEXT NOT NULL,
    state_fees TEXT NOT NULL,
    area_fees TEXT NOT NULL,
    PRIMARY KEY (code, year, modifier, modifier2)
);
CREATE TABLE IF NOT EXISTS equipment_zip_areas (
    zip TEXT NOT NULL,
    year INTEGER NOT NULL,
    area TEXT NOT NULL,
    PRIMARY KEY (zip, year)
);
CREATE TABLE IF NOT EXISTS hold_calls (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL,
    device_id TEXT NOT NULL,
    hospital_number TEXT NOT NULL,
    user_number TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'queued',
    hold_seconds INTEGER,
    scheduled_for TIMESTAMP,
    started_at TIMESTAMP,
    human_at TIMESTAMP,
    ended_at TIMESTAMP,
    menu_path TEXT,
    cost_cents INTEGER DEFAULT 0,
    end_reason TEXT,
    hospital_call_sid TEXT,
    user_call_sid TEXT,
    facility_id TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_hold_calls_bill ON hold_calls(bill_id);
CREATE INDEX IF NOT EXISTS idx_hold_calls_status ON hold_calls(status);

CREATE TABLE IF NOT EXISTS hold_call_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    call_id INTEGER NOT NULL,
    status TEXT NOT NULL,
    detail TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hospital_menu_paths (
    facility_id TEXT PRIMARY KEY,
    menu_path TEXT NOT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Whether a hospital or debt collector took a person's lump-sum settlement offer, and for how much (settlement.py).
-- subject_key is a hospital's facility_id or "collector:NAME"; no amounts are shown per person.
CREATE TABLE IF NOT EXISTS settlement_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_key TEXT NOT NULL,
    bill_id INTEGER,
    reporter TEXT,
    outcome TEXT NOT NULL,
    balance REAL NOT NULL,
    settled REAL,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_settlement_results_subject ON settlement_results(subject_key);
CREATE INDEX IF NOT EXISTS idx_settlement_results_bill ON settlement_results(bill_id);

-- What the hospital decided on a financial assistance application, as the person told us (assistance_outcomes.py).
CREATE TABLE IF NOT EXISTS assistance_decisions (
    bill_id INTEGER PRIMARY KEY,
    facility_id TEXT,
    decision TEXT NOT NULL,
    fpl_percentage INTEGER,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_assistance_decisions_facility ON assistance_decisions(facility_id);

-- Typical days from a delivered dispute letter to the hospital's reply, refreshed daily (reply_times.py).
CREATE TABLE IF NOT EXISTS hospital_reply_times (
    facility_id TEXT PRIMARY KEY,
    median_days INTEGER NOT NULL,
    disputes INTEGER NOT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- What we've learned about where each hospital's billing office takes disputes (billing_directory.py).
CREATE TABLE IF NOT EXISTS billing_address_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    facility_id TEXT NOT NULL,
    address_key TEXT NOT NULL,
    address_json TEXT NOT NULL,
    source TEXT NOT NULL,
    evidence TEXT NOT NULL,
    bill_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (facility_id, address_key, source, evidence)
);
CREATE INDEX IF NOT EXISTS idx_billing_address_reports_facility ON billing_address_reports(facility_id);

CREATE TABLE IF NOT EXISTS phone_verifications (
    device_id TEXT NOT NULL,
    phone_hash TEXT NOT NULL,
    verified_at TIMESTAMP NOT NULL,
    PRIMARY KEY (device_id, phone_hash)
);

CREATE TABLE IF NOT EXISTS hold_call_credits (
    transaction_id TEXT PRIMARY KEY,
    device_id TEXT NOT NULL,
    used INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS rule_demotions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rule_id TEXT NOT NULL,
    facility_id TEXT NOT NULL DEFAULT '',
    precision REAL NOT NULL,
    sample INTEGER NOT NULL,
    demoted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    above_since TIMESTAMP,
    lifted_at TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_rule_demotions_rule ON rule_demotions(rule_id, facility_id);

CREATE TABLE IF NOT EXISTS shadow_findings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    rule_id TEXT NOT NULL,
    finding_type TEXT NOT NULL,
    severity TEXT,
    details TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_shadow_findings_rule ON shadow_findings(rule_id);

CREATE TABLE IF NOT EXISTS hospital_code_lookup (
    facility_id TEXT NOT NULL,
    description_norm TEXT NOT NULL,
    cpt_code TEXT NOT NULL,
    source TEXT NOT NULL,
    source_url TEXT,
    seen_count INTEGER NOT NULL DEFAULT 1,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_code_lookup_unique ON hospital_code_lookup(facility_id, description_norm, cpt_code);
CREATE INDEX IF NOT EXISTS idx_code_lookup_desc ON hospital_code_lookup(facility_id, description_norm);

CREATE TABLE IF NOT EXISTS inbound_mail_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_inbound_mail_device ON inbound_mail_log(device_id, created_at);

-- What became of an emailed bill that didn't end up in My bills, so the app can say so. Never the email's words or sender.
CREATE TABLE IF NOT EXISTS inbound_notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    reason TEXT NOT NULL,
    appeal_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_inbound_notes_device ON inbound_notes(device_id, created_at);

-- Received emails already turned into a bill, so a repeated webhook doesn't read the same bill twice.
CREATE TABLE IF NOT EXISTS inbound_emails_seen (
    email_id TEXT PRIMARY KEY,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS bill_notices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    kind TEXT NOT NULL,
    message TEXT NOT NULL,
    items_json TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_bill_notices_bill ON bill_notices(bill_id);

CREATE TABLE IF NOT EXISTS payer_aliases (
    alias TEXT PRIMARY KEY,
    canonical TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS extraction_corrections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    line_index INTEGER NOT NULL,
    field TEXT NOT NULL,
    extracted_value TEXT,
    confirmed_value TEXT,
    issue_kind TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_extraction_corrections_bill ON extraction_corrections(bill_id);

CREATE TABLE IF NOT EXISTS line_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER REFERENCES bills(id),
    date_of_service DATE,
    cpt_code TEXT,
    description TEXT,
    quantity INTEGER DEFAULT 1,
    charged_amount REAL,
    insurance_paid REAL,
    insurance_adjustment REAL,
    patient_responsibility REAL,
    medicare_rate REAL,
    markup_multiple REAL,
    extraction_confidence TEXT,
    needs_confirm INTEGER DEFAULT 0,
    issue_kind TEXT,
    issue_field TEXT,
    modifiers TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_line_items_bill ON line_items(bill_id);
CREATE INDEX IF NOT EXISTS idx_line_items_cpt ON line_items(cpt_code);

-- Analysis findings
CREATE TABLE IF NOT EXISTS findings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER REFERENCES bills(id),
    line_item_id INTEGER REFERENCES line_items(id),
    finding_type TEXT,
    rule_id TEXT,
    severity TEXT,
    confidence TEXT,
    evidence_source TEXT,
    evidence_json TEXT,
    potential_savings REAL,
    message TEXT,
    details TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_findings_bill ON findings(bill_id);

-- Medicare rates
CREATE TABLE IF NOT EXISTS medicare_rates (
    cpt_code TEXT NOT NULL,
    description TEXT,
    locality TEXT NOT NULL,
    state TEXT,
    non_facility_rate REAL,
    facility_rate REAL,
    effective_year INTEGER,
    PRIMARY KEY (cpt_code, locality, effective_year)
);

CREATE INDEX IF NOT EXISTS idx_medicare_cpt ON medicare_rates(cpt_code);

-- Hospital OPPS rates
CREATE TABLE IF NOT EXISTS hospital_opps_rates (
    cpt_code TEXT NOT NULL,
    apc TEXT,
    description TEXT,
    national_payment_rate REAL,
    effective_year INTEGER,
    PRIMARY KEY (cpt_code, effective_year)
);

-- NCCI unbundling edits
CREATE TABLE IF NOT EXISTS ncci_edits (
    column_1_code TEXT NOT NULL,
    column_2_code TEXT NOT NULL,
    effective_date DATE,
    deletion_date DATE,
    modifier_indicator TEXT,
    PRIMARY KEY (column_1_code, column_2_code, effective_date)
);

-- Hospital profiles
CREATE TABLE IF NOT EXISTS hospital_profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cms_provider_id TEXT UNIQUE,
    name TEXT,
    address TEXT,
    city TEXT,
    state TEXT,
    zip TEXT,
    avg_markup_vs_medicare REAL,
    total_bills_scanned INTEGER DEFAULT 0,
    pct_with_issues REAL,
    common_issues TEXT,
    billscan_grade TEXT,
    pricing_stars INTEGER,
    accuracy_stars INTEGER,
    responsiveness_stars INTEGER,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_hospital_state ON hospital_profiles(state);
CREATE INDEX IF NOT EXISTS idx_hospital_city ON hospital_profiles(city, state);

-- ZIP to locality/region mapping
CREATE TABLE IF NOT EXISTS zip_locality_map (
    zip_prefix TEXT PRIMARY KEY,
    locality TEXT,
    state TEXT,
    region TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_zip_locality_state ON zip_locality_map(state);

-- Medicare's local doctor and ambulance rates (local_rates.py). Column order matches the files in data/published.
CREATE TABLE IF NOT EXISTS local_relative_values (
    year INTEGER, code TEXT, work REAL, office REAL, facility REAL, malpractice REAL, conversion_factor REAL,
    PRIMARY KEY (code, year)
) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS local_cost_indices (
    year INTEGER, locality TEXT, state TEXT, work REAL, practice REAL, malpractice REAL,
    PRIMARY KEY (locality, year)
) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS local_zip_codes (
    zip TEXT PRIMARY KEY, locality TEXT, density_2026 TEXT, density_2027 TEXT
) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS ambulance_fees (
    year INTEGER, locality TEXT, code TEXT, urban REAL, rural REAL, super_rural REAL, rural_miles_1_17 REAL,
    PRIMARY KEY (code, locality, year)
) WITHOUT ROWID;

-- Consent logs
CREATE TABLE IF NOT EXISTS consent_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id),
    bill_id INTEGER REFERENCES bills(id),
    consent_type TEXT NOT NULL,
    consent_version TEXT NOT NULL,
    ip_address TEXT,
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_consent_bill ON consent_logs(bill_id);

-- Audit logs
CREATE TABLE IF NOT EXISTS audit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id),
    bill_id INTEGER REFERENCES bills(id),
    action TEXT NOT NULL,
    resource_type TEXT NOT NULL,
    resource_id TEXT,
    metadata TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_audit_bill ON audit_logs(bill_id);

-- Dispute outcomes
CREATE TABLE IF NOT EXISTS dispute_outcomes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER REFERENCES bills(id),
    user_id INTEGER REFERENCES users(id),
    hospital_name TEXT,
    called_billing BOOLEAN,
    outcome TEXT,
    original_patient_owes REAL,
    final_patient_owes REAL,
    actual_savings REAL,
    notes TEXT,
    shared_publicly BOOLEAN DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Claim workflow tracking
CREATE TABLE IF NOT EXISTS dispute_claims (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    user_id INTEGER REFERENCES users(id),
    current_status TEXT NOT NULL DEFAULT 'drafted',
    channel TEXT DEFAULT 'provider_billing',
    assignee TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_dispute_claims_bill ON dispute_claims(bill_id);

CREATE TABLE IF NOT EXISTS dispute_claim_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    claim_id INTEGER NOT NULL REFERENCES dispute_claims(id),
    from_status TEXT,
    to_status TEXT NOT NULL,
    event_note TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_dispute_claim_events_claim ON dispute_claim_events(claim_id);

-- Procedure benchmarks
CREATE TABLE IF NOT EXISTS procedure_benchmarks (
    cpt_code TEXT NOT NULL,
    region TEXT NOT NULL,
    sample_size INTEGER,
    avg_charged REAL,
    median_charged REAL,
    p25_charged REAL,
    p75_charged REAL,
    min_charged REAL,
    max_charged REAL,
    medicare_rate REAL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (cpt_code, region)
);

-- Public stories
CREATE TABLE IF NOT EXISTS public_stories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER REFERENCES bills(id),
    city TEXT,
    state TEXT,
    procedure_summary TEXT,
    total_billed REAL,
    findings_summary TEXT,
    potential_savings REAL,
    actual_savings REAL,
    user_approved BOOLEAN DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Negotiations
CREATE TABLE IF NOT EXISTS negotiations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER REFERENCES bills(id),
    user_id INTEGER REFERENCES users(id),
    hospital_name TEXT,
    hospital_email TEXT,
    account_number TEXT,
    status TEXT DEFAULT 'pending_auth',
    current_stage TEXT DEFAULT 'stage_1',
    original_amount REAL,
    current_amount REAL,
    total_savings REAL DEFAULT 0,
    fee_charged REAL DEFAULT 0,
    fee_percentage REAL DEFAULT 0.15,
    fee_cap REAL DEFAULT 500,
    rounds_completed INTEGER DEFAULT 0,
    authorization_signed_at TIMESTAMP,
    card_token TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS negotiation_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    negotiation_id INTEGER REFERENCES negotiations(id),
    direction TEXT NOT NULL,
    stage TEXT,
    subject TEXT,
    body TEXT,
    patient_summary TEXT,
    ai_analysis TEXT,
    user_approved BOOLEAN DEFAULT 0,
    approved_at TIMESTAMP,
    sent_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_neg_bill ON negotiations(bill_id);
CREATE INDEX IF NOT EXISTS idx_neg_status ON negotiations(status);
CREATE INDEX IF NOT EXISTS idx_neg_msg ON negotiation_messages(negotiation_id);

-- Articles (content engine)
CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    slug TEXT UNIQUE,
    target_keyword TEXT,
    status TEXT NOT NULL DEFAULT 'backlog',
    markdown_content TEXT,
    meta_title TEXT,
    meta_description TEXT,
    validation_status TEXT,
    seo_score INTEGER,
    readability_score REAL,
    published_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- SEO hospital directory
CREATE TABLE IF NOT EXISTS hospital_directory (
    facility_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    address TEXT,
    city TEXT,
    state TEXT,
    state_slug TEXT,
    zip TEXT,
    county TEXT,
    phone TEXT,
    hospital_type TEXT,
    ownership TEXT,
    emergency_services TEXT,
    overall_rating INTEGER,
    bed_count INTEGER,
    teaching_status TEXT,
    system_affiliation TEXT,
    slug TEXT,
    last_updated DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_hospital_directory_slug ON hospital_directory(state_slug, slug);
CREATE INDEX IF NOT EXISTS idx_hospital_directory_state ON hospital_directory(state_slug);

CREATE TABLE IF NOT EXISTS hospital_quality (
    facility_id TEXT PRIMARY KEY REFERENCES hospital_directory(facility_id),
    hcahps_summary TEXT,
    patient_experience_score REAL,
    readmission_score REAL,
    mortality_score REAL,
    updated_at DATE
);

CREATE TABLE IF NOT EXISTS hospital_financials (
    facility_id TEXT PRIMARY KEY REFERENCES hospital_directory(facility_id),
    total_charges REAL,
    total_revenue REAL,
    cost_to_charge_ratio REAL,
    charity_care_amount REAL,
    charity_care_pct REAL,
    nonprofit_status INTEGER,
    has_financial_assistance_policy INTEGER,
    financial_assistance_url TEXT,
    irs_990_url TEXT,
    updated_at DATE
);

CREATE TABLE IF NOT EXISTS hospital_billing_contacts (
    facility_id TEXT PRIMARY KEY REFERENCES hospital_directory(facility_id),
    billing_phone TEXT,
    billing_address TEXT,
    financial_assistance_url TEXT,
    payment_url TEXT,
    source_url TEXT NOT NULL,
    fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hospital_procedure_prices (
    facility_id TEXT REFERENCES hospital_directory(facility_id),
    cpt_code TEXT,
    description TEXT,
    gross_charge REAL,
    cash_price REAL,
    medicare_rate REAL,
    avg_negotiated_rate REAL,
    min_negotiated_rate REAL,
    max_negotiated_rate REAL,
    state_avg_rate REAL,
    last_updated DATE,
    PRIMARY KEY (facility_id, cpt_code)
);

CREATE INDEX IF NOT EXISTS idx_hospital_prices_facility ON hospital_procedure_prices(facility_id);
CREATE INDEX IF NOT EXISTS idx_hospital_prices_cpt ON hospital_procedure_prices(cpt_code);

-- Canonical hospitals table
CREATE TABLE IF NOT EXISTS hospitals (
    facility_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    address TEXT,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    zip TEXT,
    county TEXT,
    phone TEXT,
    hospital_type TEXT,
    ownership TEXT,
    is_nonprofit INTEGER,
    emergency_services INTEGER,
    bed_count INTEGER,
    teaching_status TEXT,
    system_affiliation TEXT,
    cms_star_rating INTEGER,
    slug TEXT NOT NULL,
    state_slug TEXT NOT NULL,
    city_slug TEXT NOT NULL,
    cms_data_updated DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_hospitals_slug_scope ON hospitals(state_slug, city_slug, slug);
CREATE INDEX IF NOT EXISTS idx_hospitals_state ON hospitals(state);
CREATE INDEX IF NOT EXISTS idx_hospitals_city_state ON hospitals(city, state);

CREATE TABLE IF NOT EXISTS hcahps_scores (
    facility_id TEXT PRIMARY KEY REFERENCES hospitals(facility_id),
    overall_rating_pct_9_10 REAL,
    overall_rating_pct_7_8 REAL,
    overall_rating_pct_1_6 REAL,
    recommend_yes REAL,
    doctor_communication_top REAL,
    nurse_communication_top REAL,
    staff_responsiveness_top REAL,
    medicine_communication_top REAL,
    discharge_info_top REAL,
    care_transition_top REAL,
    hospital_cleanliness_top REAL,
    hospital_quietness_top REAL,
    survey_response_count INTEGER,
    survey_period TEXT,
    data_updated DATE
);

CREATE TABLE IF NOT EXISTS transparency_files (
    facility_id TEXT PRIMARY KEY REFERENCES hospitals(facility_id),
    file_url TEXT,
    file_format TEXT,
    file_size_mb REAL,
    has_standard_codes INTEGER,
    parse_status TEXT,
    row_count INTEGER,
    procedures_extracted INTEGER,
    last_downloaded DATE,
    last_parsed DATE,
    parse_notes TEXT
);

CREATE INDEX IF NOT EXISTS idx_transparency_status ON transparency_files(parse_status);

CREATE TABLE IF NOT EXISTS hospital_prices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    facility_id TEXT REFERENCES hospitals(facility_id),
    cpt_code TEXT NOT NULL,
    description TEXT,
    gross_charge REAL,
    cash_price REAL,
    min_negotiated_rate REAL,
    max_negotiated_rate REAL,
    avg_negotiated_rate REAL,
    medicare_rate REAL,
    markup_vs_medicare REAL,
    data_year INTEGER,
    UNIQUE(facility_id, cpt_code, data_year)
);

CREATE INDEX IF NOT EXISTS idx_hospital_prices2_facility ON hospital_prices(facility_id);
CREATE INDEX IF NOT EXISTS idx_hospital_prices2_cpt ON hospital_prices(cpt_code);

-- Pages of ours that are the same hospital as another page: kept, but sent on to it and left out of lists
CREATE TABLE IF NOT EXISTS hospital_duplicates (
    facility_id TEXT PRIMARY KEY,
    same_as TEXT NOT NULL
) WITHOUT ROWID;
CREATE VIEW IF NOT EXISTS listed_hospitals AS
    SELECT * FROM hospitals WHERE facility_id NOT IN (SELECT facility_id FROM hospital_duplicates);

-- Full price lists, see price_list.py
CREATE TABLE IF NOT EXISTS price_list (
    facility_id TEXT NOT NULL,
    cpt_code TEXT NOT NULL,
    gross REAL NOT NULL,
    gross_high REAL,
    cash REAL,
    insurer_low REAL,
    insurer_high REAL,
    PRIMARY KEY (facility_id, cpt_code)
) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS idx_price_list_code ON price_list(cpt_code, gross);
CREATE TABLE IF NOT EXISTS price_list_files (
    facility_id TEXT PRIMARY KEY,
    source_url TEXT NOT NULL,
    updated_on TEXT NOT NULL
) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS price_typical (
    scope TEXT NOT NULL,
    cpt_code TEXT NOT NULL,
    hospitals INTEGER NOT NULL,
    low REAL NOT NULL,
    typical REAL NOT NULL,
    high REAL NOT NULL,
    cash REAL,
    PRIMARY KEY (scope, cpt_code)
) WITHOUT ROWID;

-- What hospitals' Medicare filings say, see hospital_facts.py
CREATE TABLE IF NOT EXISTS hospital_facts (
    ccn TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    state TEXT NOT NULL,
    kind TEXT,
    year_start TEXT,
    year_end TEXT,
    beds INTEGER,
    charges_to_cost REAL,
    peer_ratio REAL,
    peer_scope TEXT,
    peer_hospitals INTEGER,
    charity_cost INTEGER,
    charity_pct REAL,
    uncompensated_cost INTEGER,
    net_patient_revenue INTEGER,
    stars INTEGER,
    ownership TEXT
) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS hospital_services (
    ccn TEXT NOT NULL,
    setting TEXT NOT NULL,
    code TEXT NOT NULL,
    cases INTEGER NOT NULL,
    charge INTEGER NOT NULL,
    paid INTEGER NOT NULL,
    PRIMARY KEY (ccn, setting, code)
) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS hospital_service_names (
    setting TEXT NOT NULL,
    code TEXT NOT NULL,
    name TEXT NOT NULL,
    us_charge INTEGER NOT NULL,
    us_paid INTEGER NOT NULL,
    PRIMARY KEY (setting, code)
) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS hospital_npi_ccn (
    npi TEXT PRIMARY KEY,
    ccn TEXT NOT NULL
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS billing_metrics (
    facility_id TEXT PRIMARY KEY REFERENCES hospitals(facility_id),
    avg_markup_vs_medicare REAL,
    median_markup_vs_medicare REAL,
    max_markup_vs_medicare REAL,
    procedures_compared INTEGER,
    cash_discount_avg_pct REAL,
    billing_grade TEXT,
    ungraded_reason TEXT,
    grade_confidence TEXT,
    state_rank INTEGER,
    national_percentile INTEGER,
    computed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS benchmark_averages (
    scope TEXT NOT NULL,
    cpt_code TEXT NOT NULL,
    avg_gross_charge REAL,
    avg_cash_price REAL,
    avg_markup_vs_medicare REAL,
    hospital_count INTEGER,
    computed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (scope, cpt_code)
);

CREATE INDEX IF NOT EXISTS idx_benchmark_scope ON benchmark_averages(scope);

CREATE TABLE IF NOT EXISTS hospital_content (
    facility_id TEXT PRIMARY KEY REFERENCES hospitals(facility_id),
    dispute_tips TEXT,
    meta_description TEXT,
    structured_data_json TEXT,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    model_used TEXT
);

CREATE TABLE IF NOT EXISTS data_refresh_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL,
    refresh_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    records_updated INTEGER,
    status TEXT,
    notes TEXT
);

CREATE TABLE IF NOT EXISTS price_observations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_type TEXT NOT NULL,
    source_ref TEXT NOT NULL,
    code_type TEXT NOT NULL DEFAULT 'CPT',
    code TEXT NOT NULL,
    facility_id TEXT,
    payer TEXT,
    plan_name TEXT,
    place_of_service TEXT,
    geo_zip5 TEXT,
    geo_city TEXT,
    geo_state TEXT,
    billed_amount REAL,
    allowed_amount REAL,
    cash_price REAL,
    gross_charge REAL,
    medicare_rate REAL,
    event_date DATE,
    effective_year INTEGER,
    confidence REAL DEFAULT 0.5,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(source_type, source_ref)
);

CREATE INDEX IF NOT EXISTS idx_price_obs_code ON price_observations(code);
CREATE INDEX IF NOT EXISTS idx_price_obs_geo_zip ON price_observations(geo_zip5);
CREATE INDEX IF NOT EXISTS idx_price_obs_geo_state ON price_observations(geo_state);
CREATE INDEX IF NOT EXISTS idx_price_obs_source ON price_observations(source_type);

CREATE TABLE IF NOT EXISTS fair_price_bands (
    geo_scope TEXT NOT NULL,
    geo_value TEXT NOT NULL,
    code_type TEXT NOT NULL DEFAULT 'CPT',
    code TEXT NOT NULL,
    sample_size INTEGER NOT NULL,
    p25 REAL,
    p50 REAL,
    p75 REAL,
    p90 REAL,
    confidence_mean REAL,
    method TEXT NOT NULL DEFAULT 'no_api_v1',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (geo_scope, geo_value, code_type, code, method)
);

CREATE INDEX IF NOT EXISTS idx_fair_bands_code ON fair_price_bands(code);
CREATE INDEX IF NOT EXISTS idx_fair_bands_geo ON fair_price_bands(geo_scope, geo_value);

CREATE TABLE IF NOT EXISTS dispute_payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    stripe_session_id TEXT UNIQUE,
    stripe_payment_intent_id TEXT UNIQUE,
    amount_cents INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    patient_email TEXT,
    refunded_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_dispute_payments_bill ON dispute_payments(bill_id);
CREATE INDEX IF NOT EXISTS idx_dispute_payments_session ON dispute_payments(stripe_session_id);

CREATE TABLE IF NOT EXISTS report_unlocks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL,
    stripe_session_id TEXT NOT NULL UNIQUE,
    amount_cents INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    patient_email TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    paid_at TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_report_unlocks_bill ON report_unlocks(bill_id, status);

-- Browser sign-ins to /ops. The cookie holds a random value; only its hash is kept, so a sign-in can be ended.
CREATE TABLE IF NOT EXISTS ops_sessions (
    token_hash TEXT PRIMARY KEY,
    expires_at TIMESTAMP NOT NULL
);

-- Features switched on and off from /ops/flags without a redeploy (feature_flags.py).
CREATE TABLE IF NOT EXISTS feature_flags (
    name TEXT PRIMARY KEY,
    mode TEXT NOT NULL CHECK (mode IN ('off', 'testers', 'on')),
    testers_json TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- App purchases whose bill was deleted: spent, with nothing left that says on what.
CREATE TABLE IF NOT EXISTS spent_purchases (
    purchase_key TEXT PRIMARY KEY
);

-- Bills whose verified saving has already earned free Plus (once per bill).
CREATE TABLE IF NOT EXISTS verify_rewards (
    bill_id INTEGER PRIMARY KEY,
    statement_hash TEXT UNIQUE,
    granted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Private links that open one paid report on any device. Only a hash of the link is kept.
CREATE TABLE IF NOT EXISTS report_links (
    token_hash TEXT PRIMARY KEY,
    bill_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_report_links_bill ON report_links(bill_id);

CREATE TABLE IF NOT EXISTS scan_attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    key TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_scan_attempts_key ON scan_attempts(key, created_at);

-- The app's own id for each scan, so one sent again gets the bill it already became (scan_claims.py)
CREATE TABLE IF NOT EXISTS mobile_scans (
    device_id TEXT NOT NULL,
    scan_id TEXT NOT NULL,
    process TEXT NOT NULL,
    bill_id INTEGER,
    error_status INTEGER,
    error_detail TEXT,
    error_code TEXT,
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (device_id, scan_id)
);

CREATE TABLE IF NOT EXISTS traffic_landings (
    day TEXT NOT NULL,
    source TEXT NOT NULL,
    landings INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (day, source)
);

CREATE TABLE IF NOT EXISTS esign_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    patient_name TEXT NOT NULL,
    patient_email TEXT NOT NULL,
    hipaa_signed_at TIMESTAMP,
    rep_signed_at TIMESTAMP,
    tos_signed_at TIMESTAMP,
    ip_address TEXT,
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_esign_bill ON esign_records(bill_id);

CREATE TABLE IF NOT EXISTS dispute_cases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    payment_id INTEGER REFERENCES dispute_payments(id),
    patient_name TEXT NOT NULL,
    patient_email TEXT NOT NULL,
    patient_address TEXT,
    account_number TEXT,
    hospital_billing_email TEXT,
    hospital_billing_fax TEXT,
    status TEXT NOT NULL DEFAULT 'paid',
    is_nonprofit INTEGER DEFAULT 0,
    financial_assistance_filed INTEGER DEFAULT 0,
    initial_sent_at TIMESTAMP,
    followups_sent INTEGER DEFAULT 0,
    next_followup_at DATE,
    resolved_at TIMESTAMP,
    outcome TEXT,
    actual_savings REAL,
    refunded_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_dispute_cases_bill ON dispute_cases(bill_id);
CREATE INDEX IF NOT EXISTS idx_dispute_cases_status ON dispute_cases(status);
CREATE INDEX IF NOT EXISTS idx_dispute_cases_followup ON dispute_cases(next_followup_at);

CREATE TABLE IF NOT EXISTS dispute_replies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id INTEGER NOT NULL REFERENCES dispute_cases(id),
    inbound_email_id TEXT NOT NULL UNIQUE,
    sender TEXT,
    subject TEXT,
    body TEXT,
    outcome TEXT NOT NULL,
    summary TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_dispute_replies_case ON dispute_replies(case_id);

CREATE TABLE IF NOT EXISTS followup_queue (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id INTEGER NOT NULL REFERENCES dispute_cases(id),
    followup_number INTEGER NOT NULL,
    scheduled_for DATE NOT NULL,
    sent_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_followup_case ON followup_queue(case_id);
CREATE INDEX IF NOT EXISTS idx_followup_scheduled ON followup_queue(scheduled_for, sent_at);

-- Itemized-bill requests: only what the reminder needs, never the letter itself
CREATE TABLE IF NOT EXISTS itemized_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL,
    hospital_name TEXT NOT NULL,
    remind_on DATE NOT NULL,
    reminded_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_itemized_requests_remind ON itemized_requests(remind_on, reminded_at);

-- Concierge: denied-claim appeals
CREATE TABLE IF NOT EXISTS appeal_cases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token TEXT NOT NULL UNIQUE,
    status TEXT NOT NULL DEFAULT 'awaiting_payment',
    patient_name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT,
    mailing_address TEXT,
    insurer_name TEXT NOT NULL,
    plan_type TEXT,
    member_id TEXT,
    claim_number TEXT,
    provider_name TEXT,
    service_description TEXT,
    service_date DATE,
    denial_date DATE NOT NULL,
    service_timing TEXT NOT NULL DEFAULT 'post_service',
    denial_reason TEXT NOT NULL,
    amount_denied REAL NOT NULL,
    insurer_appeal_address TEXT,
    insurer_appeal_fax TEXT,
    notes TEXT,
    denial_letter_path TEXT,
    authorization_name TEXT NOT NULL,
    price_cents INTEGER NOT NULL,
    stripe_session_id TEXT,
    letter_text TEXT,
    paid_at TIMESTAMP,
    approved_at TIMESTAMP,
    sent_at TIMESTAMP,
    sent_method TEXT,
    tracking_number TEXT,
    outcome TEXT,
    decided_at DATE,
    amount_recovered REAL,
    ops_notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_appeal_cases_status ON appeal_cases(status);
CREATE INDEX IF NOT EXISTS idx_appeal_cases_session ON appeal_cases(stripe_session_id);

-- Concierge: household bill plan
CREATE TABLE IF NOT EXISTS household_members (
    user_id INTEGER PRIMARY KEY REFERENCES users(id),
    plan TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    stripe_session_id TEXT,
    stripe_customer_id TEXT,
    stripe_subscription_id TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_household_members_subscription ON household_members(stripe_subscription_id);

CREATE TABLE IF NOT EXISTS household_documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    doc_type TEXT NOT NULL,
    provider_name TEXT,
    service_date DATE,
    amount_due REAL,
    amount_paid REAL,
    patient_responsibility REAL,
    eob_document_id INTEGER REFERENCES household_documents(id),
    file_path TEXT NOT NULL,
    original_filename TEXT,
    extraction_status TEXT NOT NULL DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_household_documents_user ON household_documents(user_id);

CREATE TABLE IF NOT EXISTS concierge_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    document_id INTEGER REFERENCES household_documents(id),
    note TEXT,
    status TEXT NOT NULL DEFAULT 'open',
    resolution TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_concierge_requests_status ON concierge_requests(status);

-- Dispute timeline and letters we mail. mail_orders has no foreign key: the payment record outlives the bill.
CREATE TABLE IF NOT EXISTS mail_orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    public_id TEXT NOT NULL UNIQUE,
    bill_id INTEGER,
    device_id TEXT,
    kind TEXT NOT NULL,
    status TEXT NOT NULL,
    letter_text TEXT,
    sender_json TEXT,
    recipient_json TEXT,
    consent_version TEXT NOT NULL,
    approved_at TIMESTAMP NOT NULL,
    amount_cents INTEGER NOT NULL,
    disputed REAL,
    stripe_session_id TEXT UNIQUE,
    stripe_payment_intent_id TEXT UNIQUE,
    paid_at TIMESTAMP,
    lob_id TEXT UNIQUE,
    tracking_number TEXT,
    expected_delivery DATE,
    cancel_until TIMESTAMP,
    cancel_requested_at TIMESTAMP,
    chargeback_at TIMESTAMP,
    alerted_status TEXT,
    attempts INTEGER NOT NULL DEFAULT 0,
    last_error_code TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_mail_orders_bill ON mail_orders(bill_id);
CREATE INDEX IF NOT EXISTS idx_mail_orders_device ON mail_orders(device_id);
CREATE INDEX IF NOT EXISTS idx_mail_orders_status ON mail_orders(status);

-- One certified mailing bought in the app with the letter. order_id is set while an order uses it and cleared if that
-- order is refunded, so the person can mail again; refunded_at is set when Apple gives the purchase back unused.
CREATE TABLE IF NOT EXISTS mail_credits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    bill_id INTEGER,
    purchase_key TEXT NOT NULL UNIQUE,
    order_id INTEGER UNIQUE,
    refunded_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_mail_credits_bill ON mail_credits(bill_id);

CREATE TABLE IF NOT EXISTS dispute_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER NOT NULL REFERENCES bills(id),
    mail_order_id INTEGER REFERENCES mail_orders(id),
    kind TEXT NOT NULL,
    occurred_at TIMESTAMP NOT NULL,
    source TEXT NOT NULL,
    external_id TEXT UNIQUE,
    detail_json TEXT
);
CREATE INDEX IF NOT EXISTS idx_dispute_events_bill ON dispute_events(bill_id);

-- Insurance denial appeals from the app's Appeals tab. No patient name, and only the last four characters of the
-- member ID and claim number: the phone keeps the full values and sends them only to write the letter.
CREATE TABLE IF NOT EXISTS device_appeals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    document_kind TEXT,
    insurer_name TEXT,
    insurer_state TEXT,
    plan_name TEXT,
    plan_type TEXT NOT NULL DEFAULT 'unknown',
    plan_type_hint TEXT,
    timing TEXT NOT NULL DEFAULT 'post_service',
    provider_name TEXT,
    service_description TEXT,
    service_codes_json TEXT,
    service_date DATE,
    letter_date DATE,
    amount_billed REAL,
    amount_denied REAL,
    plan_paid REAL,
    patient_owes REAL,
    is_prior_authorization INTEGER NOT NULL DEFAULT 0,
    is_final_decision INTEGER NOT NULL DEFAULT 0,
    denial_codes_json TEXT,
    denial_reason_text TEXT,
    category TEXT NOT NULL DEFAULT 'other',
    category_confidence REAL,
    category_basis TEXT,
    category_chosen_by_person INTEGER NOT NULL DEFAULT 0,
    printed_deadline DATE,
    appeal_address TEXT,
    appeal_fax TEXT,
    appeal_phone TEXT,
    member_id_last4 TEXT,
    claim_number_last4 TEXT,
    own_words TEXT,
    unlock_key TEXT UNIQUE,
    unlocked_at TIMESTAMP,
    doctor_asked_on DATE,
    provider_called_on DATE,
    sent_on DATE,
    denial_pages_removed_on DATE,
    sent_channel TEXT,
    decision TEXT,
    decision_on DATE,
    amount_paid REAL,
    next_level_on DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_device_appeals_device ON device_appeals(device_id);

CREATE TABLE IF NOT EXISTS appeal_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    appeal_id INTEGER NOT NULL REFERENCES device_appeals(id) ON DELETE CASCADE,
    role TEXT NOT NULL,
    path TEXT NOT NULL,
    mime_type TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_appeal_files_appeal ON appeal_files(appeal_id);

-- Family helpers: another phone that can see and work on one appeal. The owner's phone keeps names and full IDs.
CREATE TABLE IF NOT EXISTS appeal_helpers (
    appeal_id INTEGER NOT NULL REFERENCES device_appeals(id) ON DELETE CASCADE,
    device_id TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (appeal_id, device_id)
);
CREATE INDEX IF NOT EXISTS idx_appeal_helpers_device ON appeal_helpers(device_id);

-- One-time codes the owner gives a helper. Only a hash is kept.
CREATE TABLE IF NOT EXISTS appeal_invites (
    code_hash TEXT PRIMARY KEY,
    appeal_id INTEGER NOT NULL REFERENCES device_appeals(id) ON DELETE CASCADE,
    expires_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS appeal_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    appeal_id INTEGER NOT NULL REFERENCES device_appeals(id) ON DELETE CASCADE,
    kind TEXT NOT NULL,
    occurred_on DATE NOT NULL,
    detail_json TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_appeal_events_appeal ON appeal_events(appeal_id);
"""
