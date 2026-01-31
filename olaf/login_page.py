"""
Login and Sign-up Page for OLAF Platform
Beautiful black gradient design with interactive elements
"""

import streamlit as st
from auth import auth


def apply_login_styles():
    """Apply beautiful black gradient styles for login page"""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Kanit:wght@400;700;900&family=Poppins:wght@300;400;600;700&display=swap');
        
        /* Main App Background - Black Gradient */
        .stApp {
            background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 25%, #16213e 50%, #0f3460 75%, #0a0a0a 100%);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
        }
        
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        /* Hide default Streamlit elements */
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        header { visibility: hidden; }
        
        /* Login Container */
        .login-container {
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 2rem;
        }
        
        .login-box {
            background: rgba(20, 20, 30, 0.85);
            backdrop-filter: blur(20px);
            border-radius: 24px;
            padding: 3rem;
            width: 100%;
            max-width: 450px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5),
                        0 0 0 1px rgba(255, 255, 255, 0.1),
                        inset 0 1px 0 rgba(255, 255, 255, 0.1);
            animation: slideUp 0.6s ease-out;
        }
        
        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        /* Title Styling */
        .login-title {
            font-family: 'Kanit', sans-serif;
            font-size: 3.5rem;
            font-weight: 900;
            background: linear-gradient(135deg, #FF9933 0%, #FFFFFF 50%, #138808 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-align: center;
            margin-bottom: 0.5rem;
            letter-spacing: -2px;
        }
        
        .login-subtitle {
            font-family: 'Poppins', sans-serif;
            text-align: center;
            color: rgba(255, 255, 255, 0.7);
            font-size: 0.95rem;
            margin-bottom: 2.5rem;
            letter-spacing: 1px;
        }
        
        /* Input Fields */
        .stTextInput > div > div > input {
            background: rgba(255, 255, 255, 0.05) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 12px !important;
            color: white !important;
            padding: 0.75rem 1rem !important;
            font-family: 'Poppins', sans-serif !important;
            transition: all 0.3s ease !important;
        }
        
        .stTextInput > div > div > input:focus {
            background: rgba(255, 255, 255, 0.08) !important;
            border: 1px solid rgba(0, 82, 204, 0.5) !important;
            box-shadow: 0 0 0 3px rgba(0, 82, 204, 0.2) !important;
            outline: none !important;
        }
        
        .stTextInput > div > div > input::placeholder {
            color: rgba(255, 255, 255, 0.4) !important;
        }
        
        /* Labels */
        .stTextInput label {
            font-family: 'Poppins', sans-serif !important;
            font-weight: 600 !important;
            color: rgba(255, 255, 255, 0.9) !important;
            font-size: 0.9rem !important;
            margin-bottom: 0.5rem !important;
        }
        
        /* Buttons */
        .stButton > button {
            width: 100%;
            border-radius: 12px;
            border: none;
            height: 3em;
            background: linear-gradient(135deg, #0052cc 0%, #003d99 100%);
            color: white;
            font-family: 'Poppins', sans-serif;
            font-weight: 700;
            font-size: 1rem;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 1px;
            box-shadow: 0 4px 15px rgba(0, 82, 204, 0.3);
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            background: linear-gradient(135deg, #0066ff 0%, #0052cc 100%);
            box-shadow: 0 6px 20px rgba(0, 82, 204, 0.5);
        }
        
        .stButton > button:active {
            transform: translateY(0);
        }
        
        /* Secondary Button */
        .secondary-button {
            background: rgba(255, 255, 255, 0.05) !important;
            border: 1px solid rgba(255, 255, 255, 0.2) !important;
        }
        
        .secondary-button:hover {
            background: rgba(255, 255, 255, 0.1) !important;
            border: 1px solid rgba(255, 255, 255, 0.3) !important;
        }
        
        /* Toggle Switch */
        .toggle-container {
            display: flex;
            justify-content: center;
            margin: 1.5rem 0;
            gap: 1rem;
        }
        
        .toggle-option {
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: 'Poppins', sans-serif;
            font-weight: 600;
            font-size: 0.9rem;
        }
        
        .toggle-active {
            background: linear-gradient(135deg, #0052cc 0%, #003d99 100%);
            color: white;
            box-shadow: 0 4px 15px rgba(0, 82, 204, 0.3);
        }
        
        .toggle-inactive {
            background: rgba(255, 255, 255, 0.05);
            color: rgba(255, 255, 255, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        /* Error/Success Messages */
        .stAlert {
            border-radius: 12px;
            border: none;
            backdrop-filter: blur(10px);
        }
        
        /* Divider */
        .divider {
            display: flex;
            align-items: center;
            text-align: center;
            margin: 2rem 0;
            color: rgba(255, 255, 255, 0.5);
            font-family: 'Poppins', sans-serif;
            font-size: 0.85rem;
        }
        
        .divider::before,
        .divider::after {
            content: '';
            flex: 1;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .divider::before {
            margin-right: 1rem;
        }
        
        .divider::after {
            margin-left: 1rem;
        }
        
        /* Link Styling */
        .link-text {
            text-align: center;
            margin-top: 1.5rem;
            font-family: 'Poppins', sans-serif;
            color: rgba(255, 255, 255, 0.7);
            font-size: 0.9rem;
        }
        
        .link-text a {
            color: #0052cc;
            text-decoration: none;
            font-weight: 600;
            transition: color 0.3s ease;
        }
        
        .link-text a:hover {
            color: #0066ff;
        }
        
        /* Animated Background Particles */
        .particles {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: -1;
        }
        
        .particle {
            position: absolute;
            width: 2px;
            height: 2px;
            background: rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            animation: float 20s infinite;
        }
        
        @keyframes float {
            0%, 100% {
                transform: translateY(0) translateX(0);
                opacity: 0;
            }
            10% {
                opacity: 1;
            }
            90% {
                opacity: 1;
            }
            100% {
                transform: translateY(-100vh) translateX(100px);
                opacity: 0;
            }
        }
    </style>
    """, unsafe_allow_html=True)


def show_login_page():
    """Display login/signup page"""
    apply_login_styles()
    
    # Initialize session state
    if 'auth_mode' not in st.session_state:
        st.session_state.auth_mode = 'login'
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user_info' not in st.session_state:
        st.session_state.user_info = None
    
    # Center the login box
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="login-box">', unsafe_allow_html=True)
        
        # Title
        st.markdown('<h1 class="login-title">OLAF</h1>', unsafe_allow_html=True)
        st.markdown('<p class="login-subtitle">CrowdSense Platform</p>', unsafe_allow_html=True)
        
        # Toggle between Login and Sign Up
        col_toggle1, col_toggle2 = st.columns(2)
        with col_toggle1:
            if st.button("🔐 Login", key="btn_login", use_container_width=True):
                st.session_state.auth_mode = 'login'
                st.rerun()
        with col_toggle2:
            if st.button("✨ Sign Up", key="btn_signup", use_container_width=True):
                st.session_state.auth_mode = 'signup'
                st.rerun()
        
        st.markdown('<div class="divider">or</div>', unsafe_allow_html=True)
        
        # Login Form
        if st.session_state.auth_mode == 'login':
            st.markdown("### Welcome Back! 👋")
            st.markdown("Sign in to continue to OLAF")
            
            with st.form("login_form"):
                username = st.text_input("Username", placeholder="Enter your username")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                
                col_remember, col_forgot = st.columns([2, 1])
                with col_remember:
                    remember_me = st.checkbox("Remember me")
                
                submit_login = st.form_submit_button("🚀 LOGIN", use_container_width=True)
                
                if submit_login:
                    if username and password:
                        success, message, user_data = auth.login_user(username, password)
                        if success:
                            st.session_state.authenticated = True
                            st.session_state.user_info = user_data
                            st.session_state.username = username
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)
                    else:
                        st.error("Please fill in all fields!")
        
        # Sign Up Form
        else:
            st.markdown("### Create Account 🎉")
            st.markdown("Join OLAF to start exploring!")
            
            with st.form("signup_form"):
                username = st.text_input("Username", placeholder="Choose a username (min 3 chars)")
                email = st.text_input("Email", placeholder="your.email@example.com")
                password = st.text_input("Password", type="password", placeholder="Create password (min 6 chars)")
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="Re-enter password")
                
                terms = st.checkbox("I agree to the Terms & Conditions")
                
                submit_signup = st.form_submit_button("✨ SIGN UP", use_container_width=True)
                
                if submit_signup:
                    if not all([username, email, password, confirm_password]):
                        st.error("Please fill in all fields!")
                    elif password != confirm_password:
                        st.error("Passwords do not match!")
                    elif not terms:
                        st.error("Please agree to the Terms & Conditions")
                    else:
                        success, message = auth.register_user(username, email, password)
                        if success:
                            st.success(message)
                            st.info("Please login with your credentials")
                            st.session_state.auth_mode = 'login'
                            st.rerun()
                        else:
                            st.error(message)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Footer
        st.markdown("""
        <div class="link-text">
            <p>© 2024 OLAF Platform | Secure & Private</p>
        </div>
        """, unsafe_allow_html=True)


def check_authentication():
    """Check if user is authenticated"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    
    if not st.session_state.authenticated:
        show_login_page()
        return False
    return True


def logout():
    """Logout user"""
    st.session_state.authenticated = False
    st.session_state.user_info = None
    st.session_state.username = None
    st.session_state.auth_mode = 'login'
    st.rerun()
