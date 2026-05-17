import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import base64

model = joblib.load("model_sea.pkl")
df = pd.read_csv("GlobalSeaLevelRise.csv")

def set_bg(image_file):

    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(f"""
    <style>

    .stApp {{
        background-image: url("data:image/jpeg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    .card {{
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);

    padding: 18px;
    border-radius: 18px;
    margin-bottom: 18px;

    border: 1.5px solid rgba(0, 195, 255, 0.6);

    box-shadow:
        0 0 10px rgba(0,195,255,0.5),
        0 0 20px rgba(0,195,255,0.35),
        0 0 40px rgba(0,195,255,0.2);

    transition: 0.3s ease;
    }}

    .card:hover {{
    transform: translateY(-3px);

    box-shadow:
        0 0 15px rgba(0,195,255,0.7),
        0 0 30px rgba(0,195,255,0.45),
        0 0 50px rgba(0,195,255,0.25);
    }}

    h1, h2, h3 {{
        color: white !important;
        text-shadow: 0 0 10px #00c3ff,
                     0 0 20px #00c3ff,
                     0 0 30px #0099ff;
    }}

    p, label {{
        color: rgba(255,255,255,0.9) !important;
    }}

    .stButton>button {{
        background-color: #0a74da;
        color: white;
        border-radius: 10px;
        height: 45px;
        font-weight: bold;
    }}

    .stCheckbox {{
        background: rgba(255,255,255,0.12);
        padding: 10px;
        border-radius: 10px;
        margin-bottom: 8px;
    }}

    </style>
    """, unsafe_allow_html=True)

set_bg("laut.jpeg")

st.title("🌊 Sea Level Rise Dashboard")

st.markdown("""
<div class="card">
<h3>Selamat Datang</h3>
<p>
Dashboard ini menampilkan analisis kenaikan permukaan laut menggunakan data historis
dan model machine learning Linear Regression.
</p>
</div>
""", unsafe_allow_html=True)

show_heatmap = st.checkbox("📌 Tampilkan Heatmap")
show_graph = st.checkbox("📈 Tampilkan Grafik Data")
show_regression = st.checkbox("📉 Tampilkan Regresi")

if show_heatmap:

    st.markdown("""
    <div class="card">
    <h4>📌 Heatmap Korelasi</h4>
    <p>Menunjukkan hubungan antar variabel dalam dataset. Semakin biru, semakin kuat korelasi.</p>
    </div>
    """, unsafe_allow_html=True)

    corr = df[["Year", "Sea_Level_MM"]].corr()

    fig, ax = plt.subplots()

    sns.heatmap(corr, annot=True, cmap="Blues", fmt=".2f", ax=ax)

    st.pyplot(fig)

if show_graph:

    st.markdown("""
    <div class="card">
    <h4>📈 Grafik Kenaikan Permukaan Laut</h4>
    <p>Menampilkan tren kenaikan dari tahun ke tahun.</p>
    </div>
    """, unsafe_allow_html=True)

    fig, ax = plt.subplots()

    ax.plot(df["Year"], df["Sea_Level_MM"], color="#4da6ff")

    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (mm)")

    st.pyplot(fig)

if show_regression:

    st.markdown("""
    <div class="card">
    <h4>📉 Regresi Linear (Machine Learning)</h4>
    <p>Titik = data asli, garis = hasil prediksi model.</p>
    </div>
    """, unsafe_allow_html=True)

    fig, ax = plt.subplots()

    ax.scatter(df["Year"], df["Sea_Level_MM"], color="#4da6ff")

    ax.plot(df["Year"], model.predict(df[["Year"]]), color="#0a4d8c")

    st.pyplot(fig)

st.markdown("""
<div class="card">
<h4>🔮 Prediksi Kenaikan Laut</h4>
<p>Masukkan tahun untuk melihat hasil prediksi.</p>
</div>
""", unsafe_allow_html=True)

tahun_input = st.number_input("Masukkan Tahun", 1880, 2100, 2000)

if st.button("Prediksi"):

    data = pd.DataFrame({"Year": [tahun_input]})

    hasil = model.predict(data)[0][0]

    st.success(f"Prediksi kenaikan laut: {hasil:.2f} mm")

    if hasil > 100:
        st.error("Status: Bahaya")
    elif hasil > 50:
        st.warning("Status: Waspada")
    else:
        st.info("Status: Aman")