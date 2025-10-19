import streamlit as st

# Page config
st.set_page_config(
    page_title="GPA & CGPA Planner",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for premium, visually stunning design
st.markdown("""
<style>
    /* Import Premium Fonts */
    @import url('https://fonts.googleapis.com/css2?family=SF+Pro+Display:wght@200;300;400;500;600&family=Inter:wght@200;300;400;500;600&display=swap');
    
    /* Global Styles */
    * {
        font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', sans-serif;
        -webkit-font-smoothing: antialiased;
        -moz-osx-font-smoothing: grayscale;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {visibility: hidden;}
    
    /* Main background with sophisticated gradient */
    .stApp {
        background: linear-gradient(165deg, 
            #faf9f6 0%, 
            #f5f3ee 25%,
            #ebe8e0 50%,
            #f0ede5 75%,
            #faf8f3 100%
        );
        background-attachment: fixed;
    }
    
    /* Container adjustments */
    .block-container {
        padding-top: 4rem;
        padding-bottom: 4rem;
        max-width: 680px;
    }
    
    /* Sophisticated title styling */
    h1 {
        font-weight: 200 !important;
        font-size: 3.8rem !important;
        color: #1a1a1a !important;
        text-align: center;
        margin-bottom: 0.3rem !important;
        letter-spacing: -0.03em !important;
        line-height: 1.1 !important;
    }
    
    h3 {
        font-weight: 300 !important;
        font-size: 1.1rem !important;
        color: #6b6b6b !important;
        text-align: center;
        margin-bottom: 3rem !important;
        letter-spacing: 0.01em !important;
    }
    
    /* Premium card container */
    div[data-testid="stVerticalBlock"] > div:has(div.element-container) {
        background: rgba(255, 255, 255, 0.75);
        backdrop-filter: blur(20px) saturate(180%);
        -webkit-backdrop-filter: blur(20px) saturate(180%);
        border-radius: 28px;
        padding: 2.5rem;
        box-shadow: 
            0 2px 8px rgba(0, 0, 0, 0.04),
            0 8px 24px rgba(0, 0, 0, 0.06),
            0 0 0 0.5px rgba(0, 0, 0, 0.03);
        border: 0.5px solid rgba(255, 255, 255, 0.8);
        margin-bottom: 2rem;
    }
    
    /* Input field styling - ultra premium */
    .stNumberInput > div > div > input {
        border-radius: 14px !important;
        border: 1px solid rgba(0, 0, 0, 0.08) !important;
        padding: 1.1rem 1.3rem !important;
        font-size: 1rem !important;
        font-weight: 400 !important;
        background: rgba(255, 255, 255, 0.95) !important;
        color: #1a1a1a !important;
        transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04) !important;
    }
    
    .stNumberInput > div > div > input:hover {
        border-color: rgba(0, 0, 0, 0.12) !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06) !important;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #1a1a1a !important;
        box-shadow: 0 0 0 3px rgba(26, 26, 26, 0.08) !important;
        background: white !important;
    }
    
    /* Label styling */
    .stNumberInput label {
        font-weight: 400 !important;
        color: #4a4a4a !important;
        font-size: 0.92rem !important;
        letter-spacing: 0.01em !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Button - sophisticated dark design */
    .stButton > button {
        width: 100%;
        border-radius: 14px !important;
        padding: 1.1rem 1.8rem !important;
        font-size: 1.05rem !important;
        font-weight: 500 !important;
        background: #1a1a1a !important;
        color: white !important;
        border: none !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 
            0 2px 8px rgba(0, 0, 0, 0.15),
            0 8px 24px rgba(0, 0, 0, 0.12) !important;
        letter-spacing: 0.02em !important;
    }
    
    .stButton > button:hover {
        background: #000000 !important;
        box-shadow: 
            0 4px 12px rgba(0, 0, 0, 0.2),
            0 12px 32px rgba(0, 0, 0, 0.15) !important;
        transform: translateY(-2px) !important;
    }
    
    .stButton > button:active {
        transform: translateY(0) !important;
    }
    
    /* Secondary button styling */
    .stButton > button[kind="secondary"] {
        background: white !important;
        color: #1a1a1a !important;
        border: 1px solid rgba(0, 0, 0, 0.12) !important;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08) !important;
    }
    
    .stButton > button[kind="secondary"]:hover {
        background: #f8f8f8 !important;
        border-color: rgba(0, 0, 0, 0.18) !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1) !important;
    }
    
    /* Premium result card with elegant gradient */
    .result-card {
        background: linear-gradient(135deg, #2d2d2d 0%, #1a1a1a 100%);
        padding: 3.5rem 2.5rem;
        border-radius: 24px;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 
            0 8px 32px rgba(0, 0, 0, 0.18),
            0 2px 8px rgba(0, 0, 0, 0.12),
            inset 0 -1px 0 rgba(255, 255, 255, 0.1);
        position: relative;
        overflow: hidden;
    }
    
    .result-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(255, 255, 255, 0.2), 
            transparent
        );
    }
    
    .result-number {
        font-size: 6rem;
        font-weight: 200;
        color: white;
        margin: 0;
        line-height: 1;
        letter-spacing: -0.03em;
    }
    
    .result-label {
        font-size: 1.15rem;
        font-weight: 400;
        color: rgba(255, 255, 255, 0.75);
        margin-top: 1.2rem;
        letter-spacing: 0.03em;
        text-transform: uppercase;
        font-size: 0.85rem;
    }
    
    /* Info/Warning cards with refined styling */
    .info-card {
        background: white;
        padding: 2.5rem;
        border-radius: 20px;
        margin: 2rem 0;
        box-shadow: 
            0 4px 16px rgba(0, 0, 0, 0.08),
            0 1px 3px rgba(0, 0, 0, 0.06);
        border: 1px solid rgba(0, 0, 0, 0.06);
    }
    
    .info-card h2 {
        font-weight: 400 !important;
        margin-bottom: 1rem !important;
        font-size: 1.5rem !important;
    }
    
    /* Warning card - subtle amber */
    .warning-card {
        background: linear-gradient(135deg, #fff8e1 0%, #ffecb3 100%);
        border: 1px solid rgba(255, 193, 7, 0.2);
    }
    
    /* Success card - subtle green */
    .success-card {
        background: linear-gradient(135deg, #f1f8e9 0%, #dcedc8 100%);
        border: 1px solid rgba(139, 195, 74, 0.2);
    }
    
    /* Minimal progress indicator */
    .progress-dots {
        display: flex;
        justify-content: center;
        gap: 0.6rem;
        margin: 2.5rem 0;
    }
    
    .dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background-color: rgba(0, 0, 0, 0.15);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .dot.active {
        width: 28px;
        border-radius: 3px;
        background-color: #1a1a1a;
    }
    
    /* Divider - subtle and elegant */
    hr {
        margin: 2.5rem 0;
        border: none;
        height: 1px;
        background: linear-gradient(
            to right, 
            transparent, 
            rgba(0, 0, 0, 0.08), 
            transparent
        );
    }
    
    /* Footer text */
    .footer-text {
        text-align: center;
        color: rgba(0, 0, 0, 0.35);
        font-size: 0.88rem;
        font-weight: 300;
        margin-top: 3.5rem;
        letter-spacing: 0.03em;
    }
    
    /* Expander refinement */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.6) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(0, 0, 0, 0.06) !important;
        font-weight: 400 !important;
        padding: 1rem 1.2rem !important;
        transition: all 0.25s ease !important;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(255, 255, 255, 0.9) !important;
        border-color: rgba(0, 0, 0, 0.1) !important;
    }
    
    /* Column spacing */
    div[data-testid="column"] {
        padding: 0 0.5rem;
    }
    
    /* Remove extra spacing */
    .element-container {
        margin-bottom: 0 !important;
    }
    
    /* Smooth animations */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .main .block-container {
        animation: fadeIn 0.5s ease-out;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'step' not in st.session_state:
    st.session_state.step = 1
if 'subjects' not in st.session_state:
    st.session_state.subjects = [{'gp': 0.0, 'ch': 0.0}]
if 'gpa' not in st.session_state:
    st.session_state.gpa = None
if 'required_gpa' not in st.session_state:
    st.session_state.required_gpa = None

# Helper functions
def calculate_gpa(subjects):
    total_points = sum(s['gp'] * s['ch'] for s in subjects if s['gp'] > 0 and s['ch'] > 0)
    total_credits = sum(s['ch'] for s in subjects if s['ch'] > 0)
    return round(total_points / total_credits, 2) if total_credits > 0 else 0

def calculate_required_gpa(total_sem, completed_sem, current_cgpa, target_cgpa):
    remaining = total_sem - completed_sem
    if remaining <= 0:
        return None
    required = (target_cgpa * total_sem - current_cgpa * completed_sem) / remaining
    return round(required, 2)

# Progress indicator
def show_progress(current_step):
    dots = []
    for i in range(1, 4):
        if i == current_step:
            dots.append('<div class="dot active"></div>')
        else:
            dots.append('<div class="dot"></div>')
    st.markdown(f'<div class="progress-dots">{"".join(dots)}</div>', unsafe_allow_html=True)

# Main app
def main():
    # STEP 1: GPA Calculator
    if st.session_state.step == 1:
        st.markdown("# Calculate GPA")
        st.markdown("### Enter your semester grades")
        show_progress(1)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Number of subjects
        num_subjects = st.number_input(
            "Number of Subjects",
            min_value=1,
            max_value=15,
            value=len(st.session_state.subjects),
            step=1,
            key="num_subjects"
        )
        
        # Adjust subjects list
        if num_subjects != len(st.session_state.subjects):
            if num_subjects > len(st.session_state.subjects):
                st.session_state.subjects.extend(
                    [{'gp': 0.0, 'ch': 0.0} for _ in range(num_subjects - len(st.session_state.subjects))]
                )
            else:
                st.session_state.subjects = st.session_state.subjects[:num_subjects]
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Subject inputs - clean grid layout
        for i in range(num_subjects):
            with st.expander(f"Subject {i+1}", expanded=True):
                col1, col2 = st.columns(2)
                with col1:
                    gp = st.number_input(
                        "Grade Point",
                        min_value=0.0,
                        max_value=4.0,
                        value=st.session_state.subjects[i]['gp'],
                        step=0.01,
                        format="%.2f",
                        key=f"gp_{i}"
                    )
                with col2:
                    ch = st.number_input(
                        "Credit Hours",
                        min_value=0.0,
                        max_value=10.0,
                        value=st.session_state.subjects[i]['ch'],
                        step=0.5,
                        format="%.1f",
                        key=f"ch_{i}"
                    )
                st.session_state.subjects[i] = {'gp': gp, 'ch': ch}
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Calculate button
        if st.button("Calculate GPA", type="primary"):
            gpa = calculate_gpa(st.session_state.subjects)
            if gpa > 0:
                st.session_state.gpa = gpa
                st.session_state.step = 2
                st.rerun()
            else:
                st.error("Please enter valid grade points and credit hours")
    
    # STEP 2: GPA Result
    elif st.session_state.step == 2:
        st.markdown("# Your Semester GPA")
        st.markdown("### Calculated from your grades")
        show_progress(2)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display result
        st.markdown(f"""
        <div class="result-card">
            <div class="result-number">{st.session_state.gpa}</div>
            <div class="result-label">Semester GPA</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Plan Target CGPA", type="primary"):
                st.session_state.step = 3
                st.rerun()
        with col2:
            if st.button("Start Over", key="restart_2"):
                st.session_state.step = 1
                st.session_state.subjects = [{'gp': 0.0, 'ch': 0.0}]
                st.session_state.gpa = None
                st.session_state.required_gpa = None
                st.rerun()
    
    # STEP 3: CGPA Target Planner
    elif st.session_state.step == 3:
        st.markdown("# Plan Your Target")
        st.markdown("### Set your graduation goal")
        show_progress(3)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            total_sem = st.number_input(
                "Total Semesters",
                min_value=1,
                max_value=20,
                value=8,
                step=1
            )
        with col2:
            completed_sem = st.number_input(
                "Completed Semesters",
                min_value=0,
                max_value=total_sem-1,
                value=2,
                step=1
            )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col3, col4 = st.columns(2)
        with col3:
            current_cgpa = st.number_input(
                "Current CGPA",
                min_value=0.0,
                max_value=4.0,
                value=3.0,
                step=0.01,
                format="%.2f"
            )
        with col4:
            target_cgpa = st.number_input(
                "Target CGPA",
                min_value=0.0,
                max_value=4.0,
                value=3.5,
                step=0.01,
                format="%.2f"
            )
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        col_b1, col_b2 = st.columns([1, 2])
        with col_b1:
            if st.button("Back"):
                st.session_state.step = 2
                st.rerun()
        with col_b2:
            if st.button("Calculate Required GPA", type="primary", key="calc_req"):
                req_gpa = calculate_required_gpa(total_sem, completed_sem, current_cgpa, target_cgpa)
                if req_gpa is not None:
                    st.session_state.required_gpa = req_gpa
                    st.rerun()
                else:
                    st.error("Invalid input. Please check your values.")
        
        # Show result if calculated
        if st.session_state.required_gpa is not None:
            st.markdown("<br>", unsafe_allow_html=True)
            remaining = total_sem - completed_sem
            
            if st.session_state.required_gpa > 4.0:
                st.markdown(f"""
                <div class="info-card warning-card">
                    <h2 style="color: #f57c00; margin-bottom: 1rem; font-weight: 500;">Target Not Achievable</h2>
                    <p style="font-size: 1.05rem; margin: 0; color: #5d4037; line-height: 1.6;">
                        Your target CGPA of <strong>{target_cgpa}</strong> requires an average GPA of 
                        <strong>{st.session_state.required_gpa}</strong> in remaining semesters, 
                        which exceeds the maximum of 4.0.
                    </p>
                    <p style="font-size: 0.95rem; margin-top: 1rem; color: #6d4c41; line-height: 1.6;">
                        Consider adjusting your target to a more realistic goal.
                    </p>
                </div>
                """, unsafe_allow_html=True)
            elif st.session_state.required_gpa < 0:
                st.markdown(f"""
                <div class="info-card success-card">
                    <h2 style="color: #689f38; margin-bottom: 1rem; font-weight: 500;">Target Already Achieved</h2>
                    <p style="font-size: 1.05rem; margin: 0; color: #33691e; line-height: 1.6;">
                        Congratulations! You've already surpassed your target CGPA of <strong>{target_cgpa}</strong>.
                    </p>
                    <p style="font-size: 0.95rem; margin-top: 1rem; color: #558b2f; line-height: 1.6;">
                        Keep up the excellent work and consider setting a higher goal.
                    </p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-card">
                    <div class="result-number">{st.session_state.required_gpa}</div>
                    <div class="result-label">Required Average GPA</div>
                    <p style="color: rgba(255, 255, 255, 0.65); margin-top: 1.2rem; font-size: 0.95rem; letter-spacing: 0.02em;">
                        for remaining {remaining} semester{"s" if remaining != 1 else ""}
                    </p>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("Start Over", key="restart_from_3"):
            st.session_state.step = 1
            st.session_state.subjects = [{'gp': 0.0, 'ch': 0.0}]
            st.session_state.gpa = None
            st.session_state.required_gpa = None
            st.rerun()
    
    # Footer
    st.markdown('<div class="footer-text">Where every academic goal begins with clarity</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()