import streamlit as st
from datetime import datetime

st.title("Hello App")

user_input = st.text_input("Your name")

user_age = st.number_input("your age", max_value=120)

def generations_by_age(gen_yr: int) -> str:
    """
    Returns a generation label based on birth year
    """
    if 2013 <= gen_yr <= 2025:
        return "Gen Alpha"
    elif 1997 <= gen_yr <= 2012:
        return "Gen Z"
    elif 1981 <= gen_yr <= 1996:
        return "Millennial"
    elif 1965 <= gen_yr <= 1980:
        return "Gen X"
    elif 1946 <= gen_yr <= 1964:
        return "Baby Boomer"
    elif 1928 <= gen_yr <= 1945:
        return "Silent Generation"
    elif gen_yr < 1928:
        return "Greatest Generation"
    else:
        return "a future generation"


if user_input and user_age:
    current_year = datetime.now().year
    birth_year = current_year - int(user_age)

    gen = generations_by_age(birth_year)

    st.write(f"Hello, {user_input.title()} - you are a {gen}")
    
