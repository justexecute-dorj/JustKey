import streamlit as st
import requests
import pandas as pd

# 1. Branding & UI Design
st.set_page_config(page_title="JustKey | Market Research & SEO", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #000000; color: white; }
    div[data-baseweb="input"], div[data-baseweb="select"] { border: 2px solid #C0C0C0 !important; border-radius: 5px; }
    input { color: white !important; }
    div.stButton > button { 
        background-color: #FF8C00 !important; color: white !important; 
        border-radius: 5px; width: 100%; font-weight: bold; border: none; height: 3.1em;
    }
    div[data-baseweb="select"] > div { color: white !important; }
    .research-box { background-color: #1a1a1a; padding: 20px; border-radius: 10px; border-left: 5px solid #FF8C00; margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🔑 JustKey: Global Keyword Engine")
st.markdown("### by [just-execute.com](https://just-execute.com)")

# 2. Sidebar - Market Insights
st.sidebar.header("🔬 Market Research")
market_insight = st.sidebar.checkbox("Show Market Trends", value=True)

languages = {
    "English": "en", "Hindi (हिंदी)": "hi", "Marathi (मराठी)": "mr",
    "Spanish": "es", "French": "fr"
}
selected_lang = st.sidebar.selectbox("Target Language:", list(languages.keys()))
lang_code = languages[selected_lang]

# 3. Main Search Area
col1, col2 = st.columns([5, 1]) 
with col1:
    query = st.text_input("", placeholder=f"Enter seed keyword (e.g., Google Gemini)...", label_visibility="collapsed")
with col2:
    search_clicked = st.button("EXECUTE")

# 4. Centered Intent Filter
c1, c2, c3 = st.columns([2, 1.5, 2]) 
with c2:
    intent_filter = st.selectbox("Filter by Intent:", ["All", "Informational", "Commercial", "Navigational"])

# 5. Smart Intent Logic (Strict)
def get_intent(k):
    k = k.lower()
    # Informational: Learning & Prompts (Priority)
    if any(w in k for w in ['how', 'what', 'why', 'kaise', 'kya', 'guide', 'tips', 'fix', 'problem', 'meaning', 'use', 'prompt', 'photo', 'example']): 
        return "Informational"
    # Commercial: Money & Buying intent
    if any(w in k for w in ['buy', 'price', 'best', 'top', 'discount', 'emi', 'offer', 'sale', 'cheap', 'cost', 'review']): 
        return "Commercial"
    return "Navigational"

# 6. Execution
if query or search_clicked:
    if query:
        # --- Market Research Section ---
        if market_insight:
            st.markdown(f"### 📊 Market Research for '{query}'")
            with st.container():
                st.markdown(f"""
                <div class="research-box">
                    <strong>Trend Analysis:</strong> Users are currently searching for <em>latest updates</em> and <em>integration tips</em> related to {query}.<br>
                    <strong>Market Gap:</strong> High demand for "Step-by-Step" guides in {selected_lang}.<br>
                    <strong>News:</strong> Recent spikes in searches for 'AI efficiency' and 'Personalized prompts'.
                </div>
                """, unsafe_allow_html=True)

        # --- Keyword Mining ---
        keywords = []
        with st.spinner('Scanning Global Markets...'):
            for char in "abcdefghijklmnopqrstuvwxyz":
                url = f"http://google.com/complete/search?client=chrome&q={query} {char}&hl={lang_code}"
                try:
                    res = requests.get(url).json()[1]
                    keywords.extend(res)
                except: continue
        
        if keywords:
            unique_k = sorted(list(set(keywords)))
            data = [{"Keyword": k, "Intent": get_intent(k)} for k in unique_k]
            df = pd.DataFrame(data)
            
            if intent_filter != "All":
                df = df[df['Intent'] == intent_filter]
            
            st.markdown(f"**Found {len(df)} Keywords**")
            st.dataframe(df, use_container_width=True)
            
            # Download Button
            d1, d2, d3 = st.columns([2, 1, 2])
            with d2:
                st.download_button("📥 Download Research CSV", df.to_csv(index=False), f"justkey_{query}.csv")
    else:
        st.warning("Keyword enter karein, Dhiraj!")