import streamlit as st
import pandas as pd

st.title("Adoption Chart")


data = {
    "Pet Type": ["Dog", "Cat", "Other"],
    "Adoption Count": [150, 120, 30]
}
df = pd.DataFrame(data)


st.write("Adoption Statistics")
st.bar_chart(df.set_index("Pet Type"))
