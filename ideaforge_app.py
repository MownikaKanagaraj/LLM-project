import streamlit as st
import time
from core_logic import generate_idea, AI_CONTEXT

# --- Page Configuration ---
st.set_page_config(
    page_title="IdeaForge AI | NLP-Powered Startup Generator",
    page_icon="🤖",
    layout="wide"
)

# --- Custom CSS (Pink Glassmorphism Theme) ---
def local_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

    :root {
        --primary-gradient: linear-gradient(135deg, #f472b6 0%, #db2777 100%);
        --bg-dark: #0f172a;
        --card-bg: rgba(30, 41, 59, 0.7);
        --glass-border: rgba(255, 255, 255, 0.1);
        --text-primary: #f8fafc;
        --accent: #f472b6;
        --nlp-glow: rgba(244, 114, 182, 0.2);
    }

    /* Main Background */
    .stApp {
        background-color: var(--bg-dark);
        color: var(--text-primary);
        font-family: 'Inter', sans-serif;
    }

    /* Pink Background Blobs */
    .stApp::before {
        content: "";
        position: fixed;
        top: -100px;
        left: -100px;
        width: 500px;
        height: 500px;
        background: radial-gradient(circle, rgba(236, 72, 153, 0.3) 0%, transparent 70%);
        z-index: -1;
        filter: blur(80px);
    }

    .stApp::after {
        content: "";
        position: fixed;
        bottom: -50px;
        right: -50px;
        width: 400px;
        height: 400px;
        background: radial-gradient(circle, rgba(190, 24, 93, 0.3) 0%, transparent 70%);
        z-index: -1;
        filter: blur(80px);
    }

    /* Glassmorphism Cards */
    .glass-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--glass-border);
        border-radius: 1.5rem;
        padding: 2rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 2rem;
    }

    /* NLP Box */
    .nlp-box {
        background: rgba(15, 23, 42, 0.4);
        border: 1px solid var(--accent);
        border-radius: 1rem;
        padding: 1rem;
        margin-top: 1rem;
        box-shadow: 0 0 15px var(--nlp-glow);
    }

    /* AI Title Effect */
    .ai-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: var(--primary-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
        text-align: center;
    }

    /* Buttons */
    .stButton>button {
        background: var(--primary-gradient);
        color: white;
        border: none;
        border-radius: 0.75rem;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s;
        width: 100%;
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px -10px #db2777;
        color: white;
    }

    /* Custom Tag Styles */
    .tag {
        background: rgba(244, 114, 182, 0.1);
        color: var(--accent);
        padding: 0.25rem 0.75rem;
        border-radius: 2rem;
        font-size: 0.8rem;
        font-weight: 600;
        margin-right: 0.5rem;
        border: 1px solid rgba(244, 114, 182, 0.2);
    }
    
    .nlp-tag {
        background: rgba(34, 211, 238, 0.1);
        color: #22d3ee;
        padding: 0.2rem 0.6rem;
        border-radius: 0.5rem;
        font-size: 0.75rem;
        margin-right: 0.4rem;
    }
    
    .idea-item h4 {
        color: var(--accent);
        margin-bottom: 0.5rem;
        font-size: 1rem;
    }
    
    .feature-item {
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
    }
    
    .feature-item::before {
        content: "✦";
        color: var(--accent);
        margin-right: 0.75rem;
    }
    
    #MainMenu, footer, header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# --- UI Screens ---
def login_screen():
    st.markdown('<h1 class="ai-title">IdeaForge AI</h1>', unsafe_allow_html=True)
    cols = st.columns([1, 1.5, 1])
    with cols[1]:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Login to AI Portal")
        email = st.text_input("Project Lead Email", placeholder="student@college.edu")
        password = st.text_input("Access Key", type="password", placeholder="••••••••")
        if st.button("Unlock Dashboard"):
            if email and password:
                st.session_state.auth = True
                st.session_state.email = email
                st.rerun()
            else: st.warning("Credentials required.")
        st.markdown('</div>', unsafe_allow_html=True)

def dashboard_screen():
    st.markdown(f'<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 2rem;">'
                f'<h2 style="margin:0; background:var(--primary-gradient); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">IdeaForge AI Dashboard</h2>'
                f'<div><span style="color:var(--accent); margin-right:1rem;">{st.session_state.email}</span>'
                f'</div></div>', unsafe_allow_html=True)

    # Generator View
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("Idea Generator")
    problem = st.text_area("User Statement / Problem Area", placeholder="Describe the problem you want to solve with AI...")
    
    c1, c2 = st.columns(2)
    with c1:
        ind = st.selectbox("Market Domain", ["Tech", "Health", "Edu", "Fin", "Eco", "Cyber"])
        usr = st.selectbox("Target Persona", ["Juniors", "Corporates", "Clinics", "Founders", "Gen-Z"])
    with c2:
        tec = st.selectbox("Core Technology", ["Artificial Intelligence", "Blockchain", "IoT", "Data Analytics", "Mobile Apps"])
        mkt = st.selectbox("Scale", ["Local", "National", "Global"])
        
    if st.button("✨ Initialize NLP Generation"):
        with st.spinner("AI analyzing intent..."):
            time.sleep(1.2)
            st.session_state.active_idea = generate_idea(problem, ind, usr, tec, mkt)
            if not any(i['name'] == st.session_state.active_idea['name'] for i in st.session_state.history):
                st.session_state.history.append(st.session_state.active_idea)
    st.markdown('</div>', unsafe_allow_html=True)

    # NLP Analysis View
    if st.session_state.active_idea:
        idea = st.session_state.active_idea
        nlp = idea['nlp']
        
        st.markdown('<div class="glass-card" style="border-left: 5px solid var(--accent);">', unsafe_allow_html=True)
        st.markdown(f'<h2 style="color:var(--accent);">{idea["name"]}</h2>', unsafe_allow_html=True)
        st.markdown(f'<p style="font-style:italic; color:#f9a8d4; margin-bottom:1rem;">"{idea["tagline"]}"</p>', unsafe_allow_html=True)
        
        # NLP Intel Box
        st.markdown('<div class="nlp-box">', unsafe_allow_html=True)
        st.markdown(f'<strong>AI Intelligence Analysis:</strong><br>', unsafe_allow_html=True)
        st.markdown(f'Sentiment: <span class="tag">{nlp["tone"]} ({nlp["sentiment"]})</span> '
                    f'Subjectivity: <span class="tag">{nlp["subjectivity"]}</span>', unsafe_allow_html=True)
        if nlp['phrases']:
            st.markdown('<div style="margin-top:0.5rem;">Extracted Keywords: ' + 
                        "".join([f'<span class="nlp-tag">{p}</span>' for p in nlp['phrases']]) + '</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.divider()
        
        col_l, col_r = st.columns(2)
        with col_l:
            st.markdown(f'<div class="idea-item"><h4>Generated Strategy</h4><p>{idea["solution"]}</p></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="idea-item"><h4>Revenue Path</h4><p>{idea["revenue"]}</p></div>', unsafe_allow_html=True)
        with col_r:
            st.markdown(f'<div class="idea-item"><h4>Market Insight</h4><p>{idea["potential"]}</p></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="idea-item"><h4>Primary Stack</h4><p>{idea["tech"]} Logic</p></div>', unsafe_allow_html=True)
            
        st.markdown('<div style="margin-top:1.5rem;"><h4>Core Product Features</h4></div>', unsafe_allow_html=True)
        fc1, fc2 = st.columns(2)
        for i, f in enumerate(idea['features']):
            with (fc1 if i % 2 == 0 else fc2): st.markdown(f'<div class="feature-item">{f}</div>', unsafe_allow_html=True)
            
        if st.button("Explore Detailed Roadmap"):
            st.session_state.view = "details"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # History
    if st.session_state.history:
        st.subheader("Global Discovery History")
        h_cols = st.columns(3)
        for i, h in enumerate(reversed(st.session_state.history[-6:])):
            with h_cols[i % 3]:
                st.markdown(f'<div class="glass-card" style="padding:1rem;"><h4 style="margin:0; color:var(--accent);">{h["name"]}</h4>'
                            f'<p style="font-size:0.75rem; color:#94a3b8;">{h["industry"]} | {h["nlp"]["tone"]}</p></div>', unsafe_allow_html=True)
                if st.button(f"Reload {h['name']}", key=f"h_{i}"):
                    st.session_state.active_idea = h
                    st.rerun()

def details_screen():
    idea = st.session_state.active_idea
    if not idea: st.session_state.view = "dashboard"; st.rerun()
    
    st.markdown(f'<h1 class="ai-title">{idea["name"]}</h1>', unsafe_allow_html=True)
    st.markdown(f'<p style="text-align:center; font-size:1.5rem; color:var(--accent);">"{idea["tagline"]}"</p>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="idea-item"><h4>NLP Intent Check</h4><p>{idea["problem"]}</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="idea-item"><h4>User Base</h4><p>{idea["target"]}</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="idea-item"><h4>Revenue Path</h4><p>{idea["revenue"]}</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="idea-item"><h4>AI Solution Architecture</h4><p>{idea["solution"]}</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="idea-item"><h4>Market Forecast</h4><p>{idea["potential"]}</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="idea-item"><h4>Primary Stack</h4><p>{idea["tech"]} Logic</p></div>', unsafe_allow_html=True)
    
    st.divider()
    st.markdown('<h4>Detailed Feature Roadmap</h4>', unsafe_allow_html=True)
    fc1, fc2 = st.columns(2)
    for i, f in enumerate(idea['features']):
        with (fc1 if i % 2 == 0 else fc2): st.markdown(f'<div class="feature-item">{f}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    if st.button("← Back to Workspace"): st.session_state.view = "dashboard"; st.rerun()

# --- Entry Point ---
def main():
    local_css()
    if 'auth' not in st.session_state: st.session_state.auth = False
    if 'history' not in st.session_state: st.session_state.history = []
    if 'active_idea' not in st.session_state: st.session_state.active_idea = None
    if 'view' not in st.session_state: st.session_state.view = "dashboard"

    if not st.session_state.auth: login_screen()
    else:
        if st.session_state.view == "details": details_screen()
        else: dashboard_screen()

if __name__ == "__main__":
    main()
