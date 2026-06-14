-- ============================================================
-- Florida Pharmacy Healthcare Analytics
-- Analytical Queries
-- Author: Melaine Fernandez Sarduy
-- ============================================================

-- ── 1. PATIENT VOLUME BY FACILITY AND CITY ───────────────
-- Which facilities have the highest patient load?
SELECT
    f.city,
    f.facility_name,
    f.beds,
    COUNT(p.patient_id) AS total_patients,
    ROUND(COUNT(p.patient_id) * 100.0 / f.beds, 1) AS occupancy_pct
FROM facilities f
LEFT JOIN patients p ON f.facility_id = p.facility_id
GROUP BY f.facility_id
ORDER BY total_patients DESC;

-- ── 2. DOCTORS SERVING MULTIPLE FACILITIES ────────────────
-- Which doctors cover the most facilities across Florida?
SELECT
    d.doctor_id,
    d.first_name || ' ' || d.last_name AS doctor_name,
    d.specialty,
    COUNT(df.facility_id) AS facilities_covered,
    GROUP_CONCAT(f.city, ', ') AS cities_served
FROM doctors d
JOIN doctor_facility df ON d.doctor_id = df.doctor_id
JOIN facilities f ON df.facility_id = f.facility_id
GROUP BY d.doctor_id
ORDER BY facilities_covered DESC
LIMIT 10;

-- ── 3. MEDICATION ADHERENCE RATE BY FACILITY ─────────────
-- Which facilities have the best/worst medication adherence?
SELECT
    f.city,
    f.facility_name,
    COUNT(rx.rx_id) AS total_prescriptions,
    SUM(CASE WHEN rx.adherent = 1 THEN 1 ELSE 0 END) AS adherent_count,
    ROUND(SUM(CASE WHEN rx.adherent = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(rx.rx_id), 1) AS adherence_rate_pct
FROM facilities f
JOIN patients p ON f.facility_id = p.facility_id
JOIN prescriptions rx ON p.patient_id = rx.patient_id
WHERE rx.status = 'Filled'
GROUP BY f.facility_id
ORDER BY adherence_rate_pct ASC;

-- ── 4. INSURANCE CLAIM REJECTION ANALYSIS ────────────────
-- What are the most common rejection reasons?
SELECT
    rejection_reason,
    COUNT(*) AS total_rejections,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM insurance_claims WHERE approved = 0), 1) AS pct_of_rejections,
    ROUND(AVG(resolution_days), 1) AS avg_resolution_days
FROM insurance_claims
WHERE approved = 0 AND rejection_reason != 'None'
GROUP BY rejection_reason
ORDER BY total_rejections DESC;

-- ── 5. CLAIM APPROVAL RATE BY INSURANCE PROVIDER ─────────
SELECT
    insurance,
    COUNT(*) AS total_claims,
    SUM(CASE WHEN approved = 1 THEN 1 ELSE 0 END) AS approved_claims,
    ROUND(SUM(CASE WHEN approved = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS approval_rate_pct,
    ROUND(AVG(CASE WHEN approved = 1 THEN amount_paid END), 2) AS avg_amount_paid,
    ROUND(AVG(resolution_days), 1) AS avg_resolution_days
FROM insurance_claims
GROUP BY insurance
ORDER BY approval_rate_pct DESC;

-- ── 6. TOP PRESCRIBED MEDICATIONS ────────────────────────
SELECT
    m.medication_name,
    m.drug_class,
    COUNT(rx.rx_id) AS times_prescribed,
    ROUND(COUNT(rx.rx_id) * 100.0 / (SELECT COUNT(*) FROM prescriptions), 1) AS pct_of_all_rx,
    SUM(CASE WHEN rx.status = 'Rejected' THEN 1 ELSE 0 END) AS rejections,
    ROUND(AVG(rx.copay), 2) AS avg_copay
FROM medications m
JOIN prescriptions rx ON m.medication_id = rx.medication_id
GROUP BY m.medication_id
ORDER BY times_prescribed DESC
LIMIT 10;

-- ── 7. PATIENT DIAGNOSIS DISTRIBUTION ────────────────────
SELECT
    primary_diagnosis,
    COUNT(*) AS patient_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM patients), 1) AS pct_of_patients,
    ROUND(AVG(age), 1) AS avg_age
FROM patients
GROUP BY primary_diagnosis
ORDER BY patient_count DESC;

-- ── 8. CITY-LEVEL PHARMACY PERFORMANCE SUMMARY ───────────
SELECT
    f.city,
    COUNT(DISTINCT f.facility_id) AS total_facilities,
    COUNT(DISTINCT p.patient_id) AS total_patients,
    COUNT(DISTINCT df.doctor_id) AS total_doctors,
    COUNT(DISTINCT rx.rx_id) AS total_prescriptions,
    ROUND(SUM(CASE WHEN rx.adherent = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(rx.rx_id), 1) AS adherence_rate_pct,
    ROUND(SUM(CASE WHEN c.approved = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(c.claim_id), 1) AS claim_approval_rate_pct
FROM facilities f
LEFT JOIN patients p ON f.facility_id = p.facility_id
LEFT JOIN doctor_facility df ON f.facility_id = df.facility_id
LEFT JOIN prescriptions rx ON p.patient_id = rx.patient_id
LEFT JOIN insurance_claims c ON p.patient_id = c.patient_id
GROUP BY f.city
ORDER BY total_patients DESC;
