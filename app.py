import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Encryption Dashboard", layout="wide")

# -------------------------------
# CUSTOM STYLING
# -------------------------------
st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 40px;
    color: #4CAF50;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🔐 Encryption Algorithm Analysis Dashboard</p>', unsafe_allow_html=True)

# -------------------------------
# LOAD DATA (CSV ✅)
# -------------------------------
df = pd.read_csv("cryptography_dataset_enhanced.csv")

# -------------------------------
# FEATURE ENGINEERING
# -------------------------------
df['Plain_Length'] = df['Plaintext'].astype(str).apply(len)
df['Cipher_Length'] = df['Ciphertext'].astype(str).apply(len)

# -------------------------------
# SIDEBAR FILTER
# -------------------------------
st.sidebar.header("🔍 Filter Data")

algorithms = st.sidebar.multiselect(
    "Select Algorithm",
    options=df['Algorithm'].unique(),
    default=df['Algorithm'].unique()
)

filtered_df = df[df['Algorithm'].isin(algorithms)]

# -------------------------------
# KPI CARDS
# -------------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(filtered_df))
col2.metric("Unique Algorithms", filtered_df['Algorithm'].nunique())
col3.metric("Avg Cipher Length", round(filtered_df['Cipher_Length'].mean(), 2))

# -------------------------------
# PROJECT DESCRIPTION
# -------------------------------
st.markdown("""
### 📘 Project Overview
This dashboard presents a comparative study of encryption algorithms such as AES, DES, RC4, Blowfish, and SHA-256. 
It analyzes ciphertext behavior, algorithm distribution, and encryption characteristics using interactive visualizations.
""")

# -------------------------------
# DATA PREVIEW
# -------------------------------
st.subheader("📄 Dataset Preview")
st.dataframe(filtered_df.head(10))

# -------------------------------
# PIE CHART (Donut)
# -------------------------------
st.subheader("📊 Algorithm Distribution")

fig1 = px.pie(
    filtered_df,
    names='Algorithm',
    hole=0.5,
    color_discrete_sequence=px.colors.sequential.RdBu,
    title="Distribution of Encryption Algorithms"
)

st.plotly_chart(fig1, use_container_width=True)

# -------------------------------
# BAR CHART (Gradient)
# -------------------------------
st.subheader("📏 Average Ciphertext Length")

avg_cipher = filtered_df.groupby('Algorithm')['Cipher_Length'].mean().reset_index()

fig2 = px.bar(
    avg_cipher,
    x='Algorithm',
    y='Cipher_Length',
    color='Cipher_Length',
    color_continuous_scale='viridis',
    text_auto=True,
    title="Average Cipher Length by Algorithm"
)

fig2.update_layout(showlegend=False)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------------
# SCATTER PLOT (Interactive ⭐)
# -------------------------------
st.subheader("📉 Plaintext vs Ciphertext Length")

fig3 = px.scatter(
    filtered_df,
    x='Plain_Length',
    y='Cipher_Length',
    color='Algorithm',
    size='Cipher_Length',
    hover_data=['Algorithm'],
    title="Relationship between Plaintext and Ciphertext"
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------------
# BOX PLOT
# -------------------------------
st.subheader("📦 Cipher Length Distribution")

fig4 = px.box(
    filtered_df,
    x='Algorithm',
    y='Cipher_Length',
    color='Algorithm',
    title="Ciphertext Length Variation"
)

st.plotly_chart(fig4, use_container_width=True)

# -------------------------------
# HISTOGRAM
# -------------------------------
st.subheader("📊 Cipher Length Frequency")

fig5 = px.histogram(
    filtered_df,
    x='Cipher_Length',
    nbins=30,
    color_discrete_sequence=['#6a0dad'],
    title="Distribution of Ciphertext Length"
)

st.plotly_chart(fig5, use_container_width=True)

# -------------------------------
# AES VS OTHERS (IMPORTANT 🔥)
# -------------------------------
st.subheader("🔐 AES vs Other Algorithms Comparison")

aes_df = filtered_df[filtered_df['Algorithm'] == 'AES']
others_df = filtered_df[filtered_df['Algorithm'] != 'AES']

col4, col5 = st.columns(2)

col4.metric("AES Avg Cipher Length", round(aes_df['Cipher_Length'].mean(), 2) if not aes_df.empty else 0)
col5.metric("Others Avg Cipher Length", round(others_df['Cipher_Length'].mean(), 2) if not others_df.empty else 0)

# -------------------------------
# DOWNLOAD BUTTON
# -------------------------------
st.subheader("⬇️ Download Processed Data")

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download CSV",
    data=csv,
    file_name='processed_data.csv',
    mime='text/csv',
)
