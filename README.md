# Paket UAS Sistem Cerdas — Telco Customer Churn (CRISP-DM + Streamlit)

## Isi Paket
1. `telco_customer_churn.ipynb` — Notebook Google Colab lengkap (CRISP-DM Tahap 1–6).
2. `app.py` — Aplikasi web Streamlit untuk deployment.
3. `requirements.txt` — Daftar dependensi Python agar cocok dengan Google Colab.

## Langkah Menjalankan
1. **Unduh Dataset:** Ambil `WA_Fn-UseC_-Telco-Customer-Churn.csv` dari Kaggle (`blastchar/telco-customer-churn`).
2. **Jalankan Colab:** Unggah `telco_customer_churn.ipynb` dan file CSV tersebut ke Google Colab, lalu klik **Runtime -> Run all**.
3. **Ambil Model:** Unduh file `model_churn.pkl` yang dihasilkan di sel paling bawah Colab.
4. **Deploy ke Streamlit Cloud:**
   - Buat repository GitHub baru dan upload: `app.py`, `requirements.txt`, dan `model_churn.pkl`.
   - Buka `https://share.streamlit.io` -> **Create app** -> pilih repository dan `app.py`.
   - Di **Advanced settings**, pilih **Python 3.12** atau **3.13** (jangan 3.14), lalu klik **Deploy**.

## Skenario Uji Web Streamlit
1. **Berisiko Tinggi Churn (`Yes`):**
   - Tenure: `2` bulan | Tagihan: `Rp 285.000` | Kontrak: `Month-to-month` | Internet: `Fiber optic` | Security: `No` | Tech Support: `No` | Pembayaran: `Electronic check`
2. **Pelanggan Loyal (`No`):**
   - Tenure: `60` bulan | Tagihan: `Rp 150.000` | Kontrak: `Two year` | Internet: `DSL` | Security: `Yes` | Tech Support: `Yes` | Pembayaran: `Credit card (automatic)`
