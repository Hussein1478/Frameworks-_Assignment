import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CORD-19 Research Metadata Explorer")

# Load dataset
try:
    df = pd.read_csv("metadata.csv")
    st.success("Dataset loaded successfully!")
except Exception as e:
    st.error(f"Error loading dataset: {e}")
    st.stop()

# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

# Show dataset preview
if st.checkbox("Show raw data"):
    st.write(df.head())

# Publications per year
st.subheader("📊 Publications Over Time")
if df["year"].notna().any():
    yearly_counts = df["year"].value_counts().sort_index()
    fig, ax = plt.subplots()
    yearly_counts.plot(kind="bar", ax=ax, color="skyblue")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Papers")
    ax.set_title("COVID-19 Papers Published Each Year")
    st.pyplot(fig)
else:
    st.warning("No year data available.")

# Top journals
st.subheader("🏛️ Top Journals")
if df["journal"].notna().any():
    top_journals = df["journal"].value_counts().head(10)
    fig, ax = plt.subplots()
    top_journals.plot(kind="barh", ax=ax, color="lightgreen")
    ax.set_xlabel("Number of Papers")
    ax.set_ylabel("Journal")
    ax.set_title("Top Journals by Publications")
    st.pyplot(fig)
else:
    st.warning("No journal data available.")
