# streamlit_app.py (Final Login/Signup Controller)

import streamlit as st

st.set_page_config(
    page_title="DiaPredict App",
    page_icon="🩺",
    layout="wide"
)

# --- Initialization of Authentication State ---
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'username' not in st.session_state:
    st.session_state.username = ""
if 'users' not in st.session_state:
    st.session_state.users = {"demo": "password123"} 

# --- Authentication Handlers ---

def login_user(username, password):
    if username in st.session_state.users and st.session_state.users[username] == password:
        st.session_state.authenticated = True
        st.session_state.username = username
        st.rerun()
    else:
        st.error("Invalid Username or Password.")

def signup_user(username, password):
    if not username or not password:
        st.error("Username and Password cannot be empty.")
        return
    if username in st.session_state.users:
        st.error("Username already taken. Please choose another.")
    else:
        st.session_state.users[username] = password
        st.session_state.authenticated = True
        st.session_state.username = username
        st.rerun()

# --- Display Content ---

if not st.session_state.authenticated:
    
    col_left, col_center, col_right = st.columns([1, 2, 1])
    
    with col_center:
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Combined and centered header for clean look
        st.markdown(
            """
            <div style='text-align: center;'>
                <h1 style='color: #4A90E2; margin-bottom: 0px;'>
                    🩺 DiaPredict: Access Panel
                </h1>
                <p style='color: #1A1A1A; opacity: 0.7; font-size: 1.1em; margin-top: 5px;'>
                    Log In or Sign Up to begin the AI Assessment.
                </p>
            </div>
            <hr style='border-top: 1px solid #ddd;'>
            """,
            unsafe_allow_html=True
        )

        tab_login, tab_signup = st.tabs(["🔒 Login", "✍️ Sign Up"])

        with tab_login:
            st.subheader("Existing User Login")
            with st.form("login_form"):
                login_username = st.text_input("Username (Demo: demo)")
                login_password = st.text_input("Password (Demo: password123)", type="password")
                login_submitted = st.form_submit_button("Access Portal", type="primary")

                if login_submitted:
                    login_user(login_username, login_password)
                    
        with tab_signup:
            st.subheader("Create a New Account")
            with st.form("signup_form"):
                signup_username = st.text_input("New Username")
                signup_password = st.text_input("New Password", type="password")
                signup_submitted = st.form_submit_button("Create Account")

                if signup_submitted:
                    signup_user(signup_username, signup_password)

else:
    # --- Welcome Screen (Shown AFTER Successful Authentication) ---
    st.title(f"👋 Welcome Back, {st.session_state.username}!")
    st.markdown("<h1 style='color: #4A90E2;'>AI Assessment Portal</h1>", unsafe_allow_html=True)
    st.markdown("---") 

    st.header("Predictive Healthcare Made Simple")
    st.write("""
    You are now logged in! Please navigate to the **Prediction** page in the sidebar 
    to begin the conversational AI intake assessment.
    """)

    if st.button("Logout", help="Log out of the application."):
        st.session_state.authenticated = False
        st.session_state.username = ""
        st.session_state.current_step = 0 
        st.rerun() 

# --- Sidebar Footer / Branding ---
st.sidebar.markdown("---")
st.sidebar.markdown("**Developed by Samretha** | **DiaPredict** v1.0")
st.sidebar.markdown("For Portfolio & Educational Use.")