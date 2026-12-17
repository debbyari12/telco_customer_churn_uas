import streamlit as st
import pandas as pd
import joblib

# 1. Muat paket model dari Colab
paket = joblib.load('model_churn.pkl')
preprocessor = paket['preprocessor']
defaults = paket['defaults']
columns = paket['columns']

st.set_page_config(page_title="Prediksi Telco Customer Churn", page_icon="📡", layout="centered")
st.title("📡 Sistem Prediksi Customer Churn (Telekomunikasi)")
st.write("Aplikasi *Early Warning System* retensi pelanggan berbasis Random Forest (CRISP-DM).")

# Pilihan model di sidebar
pilihan_model = st.sidebar.radio(
    "Pilih Skenario Model:",
    ("Class Weight (Stabil - F1 Optimal)", "SMOTE (Penyeimbangan Data Latih)")
)
model = paket['model_cw'] if "Class Weight" in pilihan_model else paket['model_smote']

st.subheader("Masukkan Data Pelanggan")
col1, col2 = st.columns(2)

with col1:
    tenure = st.slider("Lama Berlangganan (Bulan / Tenure)", 0, 72, 12)
    tagihan_rp = st.number_input(
        "Tagihan Bulanan (Rp)",
        min_value=60_000,
        max_value=400_000,
        value=210_000,
        step=10_000,
    )
    monthly_charges = tagihan_rp / 3_000  # Penyetaraan skala tagihan internet Indonesia ke USD ($20-$133)
    total_charges = monthly_charges * max(tenure, 1)
    st.caption(f"Skala model: ≈ ${monthly_charges:,.1f}/bln | Total ≈ ${total_charges:,.0f}")
    contract = st.selectbox("Jenis Kontrak", ["Month-to-month", "One year", "Two year"])

with col2:
    internet = st.selectbox("Layanan Internet", ["Fiber optic", "DSL", "No"])
    security = st.selectbox("Keamanan Online (OnlineSecurity)", ["No", "Yes", "No internet service"])
    tech_support = st.selectbox("Layanan Tech Support", ["No", "Yes", "No internet service"])
    payment = st.selectbox(
        "Metode Pembayaran",
        ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"]
    )

# Tombol Prediksi
if st.button("🔍 Prediksi Risiko Churn", type="primary"):
    input_data = defaults.copy()
    input_data['tenure'] = tenure
    input_data['MonthlyCharges'] = monthly_charges
    input_data['TotalCharges'] = total_charges
    input_data['Contract'] = contract
    input_data['InternetService'] = internet
    input_data['OnlineSecurity'] = security
    input_data['TechSupport'] = tech_support
    input_data['PaymentMethod'] = payment

    df_input = pd.DataFrame([input_data])[columns]
    X_input_clean = preprocessor.transform(df_input)

    prediksi = model.predict(X_input_clean)[0]
    prob = model.predict_proba(X_input_clean)[0]

    st.divider()
    if prediksi == 1:
        st.error(f"⚠️ **BERISIKO CHURN (Churn = Yes)** — Probabilitas Berhenti: **{prob[1]*100:.1f}%**")
        st.info("Rekomendasi Retensi: Tawarkan diskon peralihan ke kontrak 1–2 tahun atau bonus layanan Tech Support.")
    else:
        st.success(f"✅ **CENDERUNG BERTAHAN (Churn = No)** — Probabilitas Bertahan: **{prob[0]*100:.1f}%**")

    prob_df = pd.DataFrame(
        {"Probabilitas (%)": [prob[0] * 100, prob[1] * 100]},
        index=["Bertahan (No)", "Churn (Yes)"],
    )
    st.subheader("Visualisasi Probabilitas Prediksi")
    st.bar_chart(prob_df)
