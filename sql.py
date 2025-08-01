import streamlit as st
import pandas as pd
from difflib import get_close_matches

# ✅ Must be the very first Streamlit command
st.set_page_config(page_title="SQL Query Finder", layout="centered")

# Load CSV once
@st.cache_data
def load_data():
    return pd.read_csv("sql_queries.csv")

df = load_data()

# Search function
def get_best_match(instruction):
    all_instructions = df['instruction'].tolist()
    matches = get_close_matches(instruction.lower(), all_instructions, n=1, cutoff=0.5)
    if matches:
        match = matches[0]
        sql = df[df['instruction'] == match]['sql_query'].values[0]
        return sql
    else:
        return "❌ No matching SQL query found."

# Streamlit UI
st.title("🔍 Natural Language to SQL Query")
st.write("Type your instruction in plain English:")

user_input = st.text_input("📝 Enter instruction")

if user_input:
    sql_query = get_best_match(user_input)
    st.subheader("🧠 Matched SQL Query")
    st.code(sql_query, language="sql")

st.markdown("---")