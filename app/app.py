import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3
import os

st.set_page_config(page_title="FL Pharmacy Analytics", page_icon="💊", layout="wide")

# ── Load Data ─────────────────────────────────────────────
@st.cache_data
def load_data():
    base = os.path.join(os.path.dirname(__file__), '..', 'data')
    facilities    = pd.read_csv(f'{base}/facilities.csv')
    doctors       = pd.read_csv(f'{base}/doctors.csv')
    doc_facility  = pd.read_csv(f'{base}/doctor_facility.csv')
    patients      = pd.read_csv(f'{base}/patients.csv')
    medications   = pd.read_csv(f'{base}/medications.csv')
    prescriptions = pd.read_csv(f'{base}/prescriptions.csv')
    claims        = pd.read_csv(f'{base}/insurance_claims.csv')
    return facilities, doctors, doc_facility, patients, medications, prescriptions, claims

facilities, doctors, doc_facility, patients, medications, prescriptions, claims = load_data()

# ── Sidebar ────────────────────────────────────────────────
st.sidebar.image("https://img.icons8.com/fluency/96/pharmacy-shop.png", width=80)
st.sidebar.title("FL Pharmacy Analytics")
st.sidebar.markdown("---")
city_filter = st.sidebar.multiselect("Filter by City", ["Tampa", "Orlando", "Miami"], default=["Tampa", "Orlando", "Miami"])
page = st.sidebar.radio("Navigate", ["📊 Overview", "💊 Adherence", "🏦 Claims", "🔍 Patient Lookup"])

# ── Filter by city ─────────────────────────────────────────
fac_filtered = facilities[facilities['city'].isin(city_filter)]
pat_filtered = patients[patients['facility_id'].isin(fac_filtered['facility_id'])]
rx_filtered  = prescriptions[prescriptions['patient_id'].isin(pat_filtered['patient_id'])]
cl_filtered  = claims[claims['patient_id'].isin(pat_filtered['patient_id'])]

# ══════════════════════════════════════════════════════════
# PAGE 1: OVERVIEW
# ══════════════════════════════════════════════════════════
if page == "📊 Overview":
    st.title("🏥 Florida Pharmacy Healthcare Analytics")
    st.markdown("**Simulated dataset** of assisted living facilities across Tampa, Orlando, and Miami.")
    st.markdown("---")

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("🏥 Facilities", len(fac_filtered))
    col2.metric("👥 Patients", len(pat_filtered))
    col3.metric("👨‍⚕️ Doctors", len(doctors))
    col4.metric("💊 Prescriptions", len(rx_filtered))
    col5.metric("🏦 Claims", len(cl_filtered))

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("Patients per City")
        city_counts = pat_filtered.merge(fac_filtered, on='facility_id')['city'].value_counts()
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.pie(city_counts, labels=city_counts.index, autopct='%1.1f%%',
               colors=['#2196F3','#4CAF50','#FF5722'], startangle=90)
        st.pyplot(fig)
        plt.close()

    with col_b:
        st.subheader("Primary Diagnoses")
        diag = pat_filtered['primary_diagnosis'].value_counts().head(8)
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.barh(diag.index, diag.values, color='steelblue')
        ax.set_xlabel("Patients")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    st.subheader("Patients per Facility")
    fac_counts = pat_filtered.merge(fac_filtered, on='facility_id').groupby('facility_name')['patient_id'].count().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.bar(fac_counts.index, fac_counts.values, color='teal', edgecolor='white')
    ax.set_ylabel("Patients")
    ax.tick_params(axis='x', rotation=45)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ══════════════════════════════════════════════════════════
# PAGE 2: ADHERENCE
# ══════════════════════════════════════════════════════════
elif page == "💊 Adherence":
    st.title("💊 Medication Adherence Analysis")
    st.markdown("---")

    filled = rx_filtered[rx_filtered['status'] == 'Filled']
    overall = filled['adherent'].mean() * 100

    col1, col2, col3 = st.columns(3)
    col1.metric("Overall Adherence", f"{overall:.1f}%")
    col2.metric("Adherent Rx", int(filled['adherent'].sum()))
    col3.metric("Non-Adherent Rx", int((~filled['adherent']).sum()))

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("Adherence by City")
        city_adh = filled.merge(pat_filtered[['patient_id','facility_id']], on='patient_id').merge(fac_filtered[['facility_id','city']], on='facility_id')
        city_rate = city_adh.groupby('city')['adherent'].mean().mul(100)
        fig, ax = plt.subplots(figsize=(5, 4))
        colors = ['#4CAF50' if v >= overall else '#F44336' for v in city_rate.values]
        ax.bar(city_rate.index, city_rate.values, color=colors, edgecolor='white')
        ax.axhline(overall, color='navy', linestyle='--', label=f'Avg: {overall:.1f}%')
        ax.set_ylabel("Adherence Rate (%)")
        ax.set_ylim(0, 100)
        ax.legend()
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col_b:
        st.subheader("Adherence by Insurance")
        ins_adh = filled.groupby('insurance')['adherent'].mean().mul(100).sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.bar(ins_adh.index, ins_adh.values, color='mediumpurple', edgecolor='white')
        ax.axhline(overall, color='navy', linestyle='--')
        ax.set_ylabel("Adherence Rate (%)")
        ax.set_ylim(0, 100)
        ax.tick_params(axis='x', rotation=20)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    st.subheader("Adherence by Days Supply")
    supply_adh = filled.groupby('days_supply')['adherent'].mean().mul(100)
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.bar([f'{d} days' for d in supply_adh.index], supply_adh.values,
           color=['#2196F3','#4CAF50','#FF9800'], edgecolor='white', width=0.4)
    ax.set_ylabel("Adherence Rate (%)")
    ax.set_ylim(0, 100)
    for i, val in enumerate(supply_adh.values):
        ax.text(i, val + 1, f'{val:.1f}%', ha='center', fontweight='bold')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ══════════════════════════════════════════════════════════
# PAGE 3: CLAIMS
# ══════════════════════════════════════════════════════════
elif page == "🏦 Claims":
    st.title("🏦 Insurance Claims Analysis")
    st.markdown("---")

    approval_rate = cl_filtered['approved'].mean() * 100
    total_billed  = cl_filtered['amount_billed'].sum()
    total_paid    = cl_filtered['amount_paid'].sum()
    avg_days      = cl_filtered['resolution_days'].mean()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Approval Rate", f"{approval_rate:.1f}%")
    col2.metric("Total Billed", f"${total_billed:,.0f}")
    col3.metric("Total Collected", f"${total_paid:,.0f}")
    col4.metric("Avg Resolution", f"{avg_days:.1f} days")

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("Rejection Reasons")
        rejected = cl_filtered[(~cl_filtered['approved']) & (cl_filtered['rejection_reason'] != 'None')]
        reasons = rejected['rejection_reason'].value_counts()
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.barh(reasons.index, reasons.values, color='#EF5350', edgecolor='white')
        ax.set_xlabel("Count")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col_b:
        st.subheader("Approval Rate by Insurance")
        ins_app = cl_filtered.groupby('insurance')['approved'].mean().mul(100).sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(5, 4))
        colors = ['#4CAF50' if v >= approval_rate else '#FF9800' for v in ins_app.values]
        ax.bar(ins_app.index, ins_app.values, color=colors, edgecolor='white')
        ax.axhline(approval_rate, color='navy', linestyle='--')
        ax.set_ylabel("Approval Rate (%)")
        ax.set_ylim(0, 100)
        ax.tick_params(axis='x', rotation=20)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    st.subheader("Claims Data Table")
    st.dataframe(cl_filtered.head(50), use_container_width=True)

# ══════════════════════════════════════════════════════════
# PAGE 4: PATIENT LOOKUP
# ══════════════════════════════════════════════════════════
elif page == "🔍 Patient Lookup":
    st.title("🔍 Patient Lookup")
    st.markdown("---")

    patient_id = st.text_input("Enter Patient ID (e.g. P0001)").strip().upper()

    if patient_id:
        result = pat_filtered[pat_filtered['patient_id'] == patient_id]
        if result.empty:
            st.warning("Patient not found. Try a different ID.")
        else:
            p = result.iloc[0]
            fac = facilities[facilities['facility_id'] == p['facility_id']].iloc[0]

            col1, col2 = st.columns(2)
            with col1:
                st.subheader("Patient Info")
                st.write(f"**Name:** {p['first_name']} {p['last_name']}")
                st.write(f"**DOB:** {p['dob']}  |  **Age:** {p['age']}  |  **Gender:** {p['gender']}")
                st.write(f"**Diagnosis:** {p['primary_diagnosis']}")
                st.write(f"**Insurance:** {p['insurance']}")
                st.write(f"**Allergies:** {p['allergies']}")
            with col2:
                st.subheader("Facility")
                st.write(f"**Facility:** {fac['facility_name']}")
                st.write(f"**City:** {fac['city']}, FL")
                st.write(f"**Phone:** {fac['phone']}")

            st.subheader("Prescription History")
            p_rx = prescriptions[prescriptions['patient_id'] == patient_id].merge(medications, on='medication_id')
            st.dataframe(p_rx[['rx_id','medication_name','drug_class','fill_date','days_supply','status','adherent','copay']], use_container_width=True)
    else:
        st.info("Enter a Patient ID above to look up their record. Example: P0001, P0042, P0150")
