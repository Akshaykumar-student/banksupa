import streamlit as st
import pandas as pd
from supabase import create_client

SUPABASE_URL="https://hgkqdrovchteotngtnvf.supabase.co"
SUPABASE_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imhna3Fkcm92Y2h0ZW90bmd0bnZmIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYwNDEwNTQsImV4cCI6MjA4MTYxNzA1NH0.qKs4JnmI6KDyclaGldD3hj4qb-1OkJvJC003C91Qe60"

supabase=create_client(SUPABASE_URL,SUPABASE_KEY)

st.title("HDFC BANK(supabase)")

menu=("REGISTER","VIEW")
choice=st.sidebar.selectbox("Menu",menu)

if choice=="REGISTER":
    name=st.text_input("Enter Name")
    age=st.number_input("AGE",min_value=18)
    account=int(st.number_input("ACCOUNT NUMBER"))
    balance=st.number_input("BALANCE",min_value=1000)
    if st.button("Save"):
        supabase.table("users").insert({
            "name":name,
            "age":age,
            "account":account,
            "balance":balance}).execute()
        st.success("user added successfully")

if choice=="VIEW":
    st.subheader("view users")
    data=supabase.table("users").select("*").execute()
    df=pd.DataFrame(data.data)
    st.dataframe(df)
