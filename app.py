import streamlit as st
import numpy as np
import pandas as pd

# Domestic Model (from Row 2: H2:K2)
M1_DOM = 3.332504304      # Cell J2 (Opening Weekend slope)
M2_DOM = 0.1631975235     # Cell I2 (Production Budget slope)
M3_DOM = 17.93605272      # Cell H2 (CinemaScore slope)
B_DOM = -170.858763       # Cell K2 (Domestic Intercept)

# Worldwide Model (from Row 9: H9:K9)
M1_WW = 7.40580118        # Cell J9 (Opening Weekend slope)
M2_WW = 1.31420456        # Cell I9 (Production Budget slope)
M3_WW = 41.83655214       # Cell H9 (CinemaScore slope)
B_WW = -501.0544971       # Cell K9 (Worldwide Intercept)

GRADE_TO_NUM = {
    "F": 0, "D-": 1, "D": 2, "D+": 3,
    "C-": 4, "C": 5, "C+": 6,
    "B-": 7, "B": 8, "B+": 9,
    "A-": 10, "A": 11, "A+": 12
}

st.set_page_config(
    page_title="BOXOFFICEIQ",
    page_icon="🎬",
    layout="centered"
)

# Clean CSS: Green bottom-left & Purple top-right background + Hide toolbar/badges + Crisp White Tabs & Button + Top-Left Brand
st.markdown(
    """
    <style>
    /* Hide top-right toolbar, footer, status widgets, and Streamlit Cloud creator/manage badges */
    [data-testid="stToolbar"],
    [data-testid="stHeader"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="manage-app-button"],
    [class*="viewerBadge"],
    [class*="StatusWidget"],
    a[href*="streamlit.io/cloud"],
    #MainMenu,
    footer {
        display: none !important;
        visibility: hidden !important;
    }

    /* Top-Left Fixed Brand Title */
    .top-left-brand {
        position: fixed;
        top: 18px;
        left: 24px;
        z-index: 99999;
        font-size: 1.25rem;
        font-weight: 900;
        letter-spacing: 0.1em;
        color: #FFFFFF;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.5);
        user-select: none;
    }

    /* Push main content down slightly on smaller screens so it never overlaps the top-left brand */
    @media (max-width: 900px) {
        .block-container {
            padding-top: 3.5rem !important;
        }
    }

    /* Green bottom-left & Purple top-right background streaks */
    [data-testid="stAppViewContainer"] {
        background-color: #090612;
        background-image:
            radial-gradient(circle at 10% 90%, rgba(16, 185, 129, 0.45), transparent 45%),
            radial-gradient(circle at 90% 10%, rgba(168, 85, 247, 0.45), transparent 45%);
        background-attachment: fixed;
    }

    /* Frosted dark cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(14, 11, 24, 0.85);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 16px;
        padding: 12px;
        margin-bottom: 16px;
    }

    /* Top Tabs Styling */
    button[data-baseweb="tab"] {
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        color: rgba(255, 255, 255, 0.65) !important;
        padding: 10px 14px !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #FFFFFF !important;
    }
    div[data-baseweb="tab-highlight"] {
        background-color: #FFFFFF !important;
        height: 3px !important;
    }

    /* Remove extra inner border around st.form so it blends seamlessly into the card */
    [data-testid="stForm"] {
        border: none !important;
        padding: 0 !important;
    }

    /* All-White Submit buttons */
    [data-testid="stFormSubmitButton"] button {
        background: #FFFFFF !important;
        background-color: #FFFFFF !important;
        color: #090612 !important;
        font-weight: 800 !important;
        letter-spacing: 0.08em !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.6rem 1.2rem !important;
        font-size: 1.05rem !important;
        transition: opacity 0.2s ease, transform 0.1s ease;
    }
    [data-testid="stFormSubmitButton"] button p {
        color: #090612 !important;
        font-weight: 800 !important;
    }
    [data-testid="stFormSubmitButton"] button:hover {
        opacity: 0.9 !important;
    }
    </style>

    <div class="top-left-brand">🎬 BOXOFFICEIQ</div>
    """,
    unsafe_allow_html=True
)

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "HOME",
    "PREDICTOR",
    "MONTE CARLO",
    "ACCURATELY PREDICTED FILMS",
    "TOP 10"
])

# ==========================================================
# TAB 1: HOME (About the Website)
# ==========================================================
with tab1:
    with st.container(border=True):
        st.markdown(
            "<h2 style='text-align: center; font-weight: 900; letter-spacing: 0.08em; margin-bottom: 0;'>HOME</h2>",
            unsafe_allow_html=True
        )
        st.divider()

        st.markdown(
            "**BOXOFFICEIQ** is a data-driven box office forecasting and movie analytics platform built to predict "
            "a film's final theatrical run and studio profitability right after its opening weekend."
        )

        st.markdown("**What You Can Do Here:**")
        st.markdown(
            "- **Predict Final Box Office & Studio ROI (PREDICTOR):** Plug in any movie's production budget, domestic opening weekend gross, "
            "and opening-night CinemaScore to forecast its final Domestic Gross, Worldwide Gross, and whether it clears Hollywood's 2.5× break-even threshold.\n"
            "- **Simulate Thousands of Box Office Outcomes (MONTE CARLO):** Run up to 10,000 simulated theatrical runs to visualize best-case, "
            "worst-case, and profit probability distributions.\n"
            "- **Explore Real-World Accuracy (ACCURATELY PREDICTED FILMS):** See side-by-side examples of modern theatrical releases where "
            "BOXOFFICEIQ's opening-weekend projections closely matched actual final box office totals.\n"
            "- **Browse All-Time Records (TOP 10):** Compare the 10 highest-grossing global blockbusters in cinema history against the 10 biggest studio box office flops."
        )

        st.divider()
        st.caption("Select the **PREDICTOR** or **MONTE CARLO** tab at the top to test a movie, or explore the historical charts across the navigation bar.")

# ==========================================================
# TAB 2: MAIN PREDICTOR (Form-gated so it waits for "PREDICT")
# ==========================================================
with tab2:
    with st.container(border=True):
        st.subheader("PREDICTOR AND ROI PREDICTION")
        st.divider()

        with st.form("predictor_form"):
            col1_lbl, col1_in = st.columns([1.4, 1], vertical_alignment="center")
            col1_lbl.markdown("**Production Budget (\$M):**")
            budget = col1_in.number_input(
                "Production Budget (\$M)",
                min_value=0.2,
                max_value=700.0,
                value=100.0,
                step=5.0,
                label_visibility="collapsed"
            )

            col2_lbl, col2_in = st.columns([1.4, 1], vertical_alignment="center")
            col2_lbl.markdown("**Domestic Opening Weekend Gross (\$M):**")
            opening = col2_in.number_input(
                "Opening Weekend Gross (\$M)",
                min_value=0.03,
                max_value=450.0,
                value=50.0,
                step=1.0,
                label_visibility="collapsed"
            )

            col3_lbl, col3_in = st.columns([1.4, 1], vertical_alignment="center")
            col3_lbl.markdown("**Audience Score (CinemaScore):**")
