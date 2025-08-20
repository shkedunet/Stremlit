import sqlite3
import streamlit as st
from google import genai
from streamlit_option_menu import option_menu

st.header("Welcome to My Streamlit App")
st.title("Hello, Good Morning Streamlit!")

def dashboard():
    st.title('Dashboard Pge')
    st.write('Dashboard')
def aichat():
    st.title("AI Chat")
    st.write("Welcome to the AI Chat page. (Functionality not implemented yet)")
    prompt = st.text_input('Ask me Anything')
    if prompt and st.button('Send'):
        client = genai.Client(api_key="AIzaSyDfA_ScxOe0oLWbszqEB7xQ8K9J9vNsKPc")
        response = client.models.generate_content(
        model="gemini-2.5-flash", contents=prompt
        )
        st.write(response.text)
def signin():
    st.title("Sign IN")
    st.write("Please enter your credentials to sign in.")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Sign IN"):
        try:
            conn = sqlite3.connect('users.db')
            cur = conn.cursor()
            cur.execute("SELECT * FROM users WHERE username = ? AND password = ?",(username, password))
            user = cur.fetchone()
            conn.close()
            if user:
                conn = sqlite3.connect('users.db')
                cur = conn.cursor()
                cur.execute("SELECT * FROM users")
                allUsers = cur.fetchall()
                conn.close()
                st.header("User List")
                st.dataframe(allUsers)
        except sqlite3.Error as e:
            st.error(f"An error occurred: {e}")
 
def signup():
    st.title("Sign UP")
    st.write("Create a new account.")
    username = st.text_input("Username")
    age = st.number_input("Age", min_value=0, max_value=120)
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    if st.button("Sign UP"):
        try:
            conn = sqlite3.connect('users.db')
            cur = conn.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS users (username TEXT,age INTEGER,email TEXT,password TEXT)")
            cur.execute("INSERT INTO users (username, age, email, password) VALUES (?, ?, ?, ?)",
                        (username, age, email, password))
            conn.commit()
            conn.close()
            st.success("You have successfully signed up!")
        except sqlite3.Error as e:
            st.error(f"An error occurred: {e}")
def contact():
    st.write('Contact Page')
with st.sidebar:
    selected = option_menu("Home Page", ["Dashboard", 'Sign In', 'Sign Up','Contact','AI Chat'], 
        icons=['house','box-arrow-in-right','box-arrow-in-left','person-rolodex','bot'], menu_icon="cast", default_index=1)
if selected == 'Dashboard':
    dashboard()
elif selected == 'Sign In':
    signin()
elif selected == 'Sign Up':
    signup()
elif selected == 'Contact':
    contact()
elif selected == 'AI Chat':
    aichat()    



    




    
