import streamlit as st
import requests

# CONFIG
st.set_page_config(page_title="AI Shop Assistant", layout="wide")

st.sidebar.title("AI Shop Assistant")
st.sidebar.markdown("Paste your Kaggle Backend URL below.")

api_base = st.sidebar.text_input("Ngrok URL:", placeholder="https://xxxx.ngrok-free.app")

if api_base:
    api_base = api_base.rstrip("/")

# STATE MANAGEMENT
if "product_a" not in st.session_state:
    st.session_state.product_a = None
if "product_b" not in st.session_state:
    st.session_state.product_b = None

# HELPER FUNCTIONS
def fetch_product(url, key_name):
    """Calls backend to scrape URL, or allows manual fallback"""
    with st.spinner(f"Fetching Product Data..."):
        try:
            resp = requests.post(f"{api_base}/scrape", json={"url": url})
            if resp.status_code == 200:
                st.session_state[key_name] = resp.json()
                st.success(f"Loaded: {st.session_state[key_name]['title'][:50]}...")
            else:
                st.error(f"Could not scrape. Amazon might be blocking requests. ({resp.text})")
        except Exception as e:
            st.error(f"Connection Error: {e}")

# MAIN UI
st.title("Smart Shopping Assistant")
st.markdown("Give me a product link, and I'll analyze it for you.")

# Show warning only if needed
if not api_base:
    st.info("Please enter your Backend URL in the sidebar to enable product analysis.")

# --- INPUT SECTION ---
col1, col2 = st.columns([3, 1])
with col1:
    url_a = st.text_input("Product URL (Amazon/eBay/etc):")
with col2:
    st.write("") # Spacer
    st.write("") 
    if st.button("Analyze Product"):
        if url_a:
            fetch_product(url_a, "product_a")
        else:
            st.warning("Please enter a URL")

# --- MANUAL FALLBACK (If scraping fails) ---
with st.expander("Trouble loading URL? Paste details manually"):
    manual_title = st.text_input("Product Name Manual")
    manual_desc = st.text_area("Product Description Manual")
    if st.button("Set Manual Product"):
        st.session_state.product_a = {"title": manual_title, "description": manual_desc}
        st.success("Manual product data set!")

# --- FEATURES SECTION ---
if st.session_state.product_a:
    st.divider()
    st.subheader(f"Selected: {st.session_state.product_a['title']}")
    
    # Tabs for the 3 functionalities
    tab1, tab2, tab3 = st.tabs(["Summary", "Compare", "Suggestions"])

    # 1. SUMMARY
    with tab1:
        if st.button("Generate Summary"):
            with st.spinner("Analyzing..."):
                payload = {"text": f"Title: {st.session_state.product_a['title']}\nDescription: {st.session_state.product_a['description']}"}
                resp = requests.post(f"{api_base}/summarize", json=payload)
                if resp.status_code == 200:
                    st.markdown(resp.json()["summary"])
                else:
                    st.error("Error generating summary")

    # 2. COMPARE
    with tab2:
        st.write("Compare with another item:")
        url_b = st.text_input("Second Product URL:")
        
        # Fetch Product B
        if st.button("Fetch Second Product") and url_b:
            fetch_product(url_b, "product_b")
            
        if st.session_state.product_b:
            st.success(f"Ready to compare with: {st.session_state.product_b['title']}")
            
            if st.button("Run Comparison"):
                with st.spinner("Comparing products..."):
                    text_a = f"Title: {st.session_state.product_a['title']}\nDesc: {st.session_state.product_a['description']}"
                    text_b = f"Title: {st.session_state.product_b['title']}\nDesc: {st.session_state.product_b['description']}"
                    
                    resp = requests.post(f"{api_base}/compare", json={"text_a": text_a, "text_b": text_b})
                    if resp.status_code == 200:
                        st.markdown(resp.json()["comparison"])
                    else:
                        st.error("Error comparing")

    # 3. SUGGESTIONS
    with tab3:
        if st.button("Get Recommendations"):
            with st.spinner("Brainstorming alternatives..."):
                payload = {"text": f"Title: {st.session_state.product_a['title']}\nDescription: {st.session_state.product_a['description']}"}
                resp = requests.post(f"{api_base}/suggest", json=payload)
                if resp.status_code == 200:
                    st.markdown(resp.json()["suggestions"])
                else:
                    st.error("Error generating suggestions")