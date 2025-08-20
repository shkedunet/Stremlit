import streamlit as st
st.header("Welcome to My Streamlit App")
st.title("Hello, Good Morning Streamlit!")

st.image("./images/flower1.jpg",width=300,caption="Flower Image")



list = [1, 2, 3, 4, 5]
st.write("Here is a list of numbers:")
st.write(list)
st.write("<h1>This is a heading from HTML</h1>", unsafe_allow_html=True)

data = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]
st.dataframe(data)
st.table(data)
st.metric(label="Kilo Watts", value="1000", delta="100")

data = {
    "name": "Alice",
    "age": 30,
    "isStudent": False,
    "courses": [
        {"title": "Math", "credits": 3},
        {"title": "Science", "credits": 4}
    ],
    "address": None
}


st.json(data,expanded=False)