-- ============================================================
-- Florida Pharmacy Healthcare Analytics
-- Schema: Database structure and relationships
-- Author: Melaine Fernandez Sarduy
-- ============================================================

-- ── FACILITIES ───────────────────────────────────────────
CREATE TABLE IF NOT EXISTS facilities (
    facility_id     TEXT PRIMARY KEY,
    facility_name   TEXT NOT NULL,
    city            TEXT NOT NULL,
    state           TEXT DEFAULT 'FL',
    zip_code        TEXT,
    phone           TEXT,
    beds            INTEGER,
    license_number  TEXT UNIQUE
);

-- ── DOCTORS ──────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS doctors (
    doctor_id   TEXT PRIMARY KEY,
    first_name  TEXT NOT NULL,
    last_name   TEXT NOT NULL,
    specialty   TEXT,
    npi         TEXT UNIQUE,
    phone       TEXT,
    email       TEXT
);

-- ── DOCTOR-FACILITY (Many-to-Many) ───────────────────────
-- A doctor can visit multiple facilities
-- A facility can have multiple doctors
CREATE TABLE IF NOT EXISTS doctor_facility (
    doctor_id        TEXT REFERENCES doctors(doctor_id),
    facility_id      TEXT REFERENCES facilities(facility_id),
    start_date       TEXT,
    visit_frequency  TEXT,
    PRIMARY KEY (doctor_id, facility_id)
);

-- ── PATIENTS ─────────────────────────────────────────────
-- A patient belongs to exactly ONE facility
-- A patient has exactly ONE PCP
CREATE TABLE IF NOT EXISTS patients (
    patient_id        TEXT PRIMARY KEY,
    first_name        TEXT NOT NULL,
    last_name         TEXT NOT NULL,
    dob               TEXT,
    age               INTEGER,
    gender            TEXT,
    facility_id       TEXT REFERENCES facilities(facility_id),
    pcp_doctor_id     TEXT REFERENCES doctors(doctor_id),
    primary_diagnosis TEXT,
    admission_date    TEXT,
    insurance         TEXT,
    allergies         TEXT
);

-- ── PATIENT-DOCTOR VISITS (Many-to-Many) ─────────────────
-- A patient can be seen by multiple doctors
-- A doctor can see multiple patients
CREATE TABLE IF NOT EXISTS patient_doctor (
    patient_id  TEXT REFERENCES patients(patient_id),
    doctor_id   TEXT REFERENCES doctors(doctor_id),
    is_pcp      BOOLEAN DEFAULT FALSE,
    last_visit  TEXT,
    PRIMARY KEY (patient_id, doctor_id)
);

-- ── MEDICATIONS ──────────────────────────────────────────
CREATE TABLE IF NOT EXISTS medications (
    medication_id      TEXT PRIMARY KEY,
    medication_name    TEXT NOT NULL,
    drug_class         TEXT,
    unit_cost          TEXT,
    requires_prior_auth BOOLEAN DEFAULT FALSE
);

-- ── PRESCRIPTIONS ────────────────────────────────────────
CREATE TABLE IF NOT EXISTS prescriptions (
    rx_id              TEXT PRIMARY KEY,
    patient_id         TEXT REFERENCES patients(patient_id),
    doctor_id          TEXT REFERENCES doctors(doctor_id),
    medication_id      TEXT REFERENCES medications(medication_id),
    fill_date          TEXT,
    days_supply        INTEGER,
    refill_due_date    TEXT,
    actual_refill_date TEXT,
    status             TEXT,   -- Filled, Rejected, Pending
    rejection_reason   TEXT,
    insurance          TEXT,
    copay              REAL,
    adherent           BOOLEAN
);

-- ── INSURANCE CLAIMS ─────────────────────────────────────
CREATE TABLE IF NOT EXISTS insurance_claims (
    claim_id         TEXT PRIMARY KEY,
    rx_id            TEXT REFERENCES prescriptions(rx_id),
    patient_id       TEXT REFERENCES patients(patient_id),
    insurance        TEXT,
    submitted_date   TEXT,
    approved         BOOLEAN,
    rejection_reason TEXT,
    amount_billed    REAL,
    amount_paid      REAL,
    resolution_days  INTEGER
);
