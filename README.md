# Frameworks-_Assignment
# Frameworks-_Assignment

# CORD-19 Metadata Explorer

This project analyzes a **sample of the CORD-19 metadata dataset** and displays insights using **Streamlit**.

## 📌 Project Parts
1. **Data Loading & Exploration** (Jupyter Notebook)
   - Load `metadata.csv`
   - Inspect rows, columns, datatypes, missing values
2. **Data Cleaning & Preparation**
   - Handle missing data
   - Convert dates, extract year
   - Add abstract word count
3. **Data Analysis & Visualization**
   - Publications per year
   - Top journals
   - Word cloud of titles
   - Papers by source
4. **Streamlit Application**
   - Interactive filters
   - Publications over time
   - Top journals
   - Word cloud
   - Sample data preview
5. **Documentation & Reflection**
   - Learned how to clean, analyze, and visualize real-world research data
   - Main challenge: working with missing values and making visualizations meaningful
   - Streamlit made it easy to turn analysis into a simple web app

## ▶ Run the App
```bash
pip install pandas matplotlib seaborn streamlit wordcloud
streamlit run app.py
