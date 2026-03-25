import streamlit as st
import google.generativeai as genai
import time

# Configuración visual de la página
st.set_page_config(page_title="InsightPulse V1.0", page_icon="🛡️", layout="centered")

# Inyectar el "Aro que respira" y estilo militar
st.markdown("""
<style>
    body { background-color: #0e1117; color: #ffffff; }
    .ring { width: 150px; height: 150px; border: 5px solid #4a7ab5; border-radius: 50%; 
            margin: auto; animation: pulse 3s infinite; box-shadow: 0 0 20px #4a7ab5; }
    @keyframes pulse { 0% { transform: scale(0.95); opacity: 0.4; } 50% { transform: scale(1.05); opacity: 1; } 100% { transform: scale(0.95); opacity: 0.4; } }
    .status { text-align: center; color: #4a7ab5; font-family: monospace; margin-top: 10px; }
</style>
<div class="ring"></div>
<div class="status">SYSTEM ONLINE | COGNITIVE ENGINE: GEMINI 3.1 PRO</div>
""", unsafe_allow_html=True)

st.title("🛡️ INSIGHTPULSE: Decision Intelligence")

# Barra lateral para la API Key (para que sea seguro)
with st.sidebar:
    st.header("Authentication")
    api_key = st.text_input("Enter Gemini API Key:", type="password")
    st.info("Get your key at aistudio.google.com")

if api_key:
    genai.configure(api_key=api_key)
    
    # Configuración del modelo con el Prompt de la Tríada
    model = genai.GenerativeModel(
        model_name="gemini-3.1-pro-preview",
        system_instruction="""You are 'InsightPulse Core,' a Decision Intelligence System (JADC2 Compliant). 
        Strictly execute: 1. ANALYST (Primary facts), 2. CHALLENGER (Red Teaming/Bias), 3. SYNTHESIZER (Final logic + Confidence Score). 
        Use Google Search for real-time validation."""
    )

    query = st.text_area("DIRECTIVE INPUT:", placeholder="Analyze current threats in the Strait of Hormuz...")

    if st.button("EXECUTE DELIBERATION"):
        if query:
            with st.status("Processing Intelligence...", expanded=True) as status:
                st.write("🔍 Analyst gathering data...")
                time.sleep(1)
                st.write("⚔️ Challenger testing hypotheses...")
                time.sleep(1)
                
                # Llamada real a la IA con búsqueda en Google
                response = model.generate_content(query, tools=[{'google_search_retrieval': {}}])
                
                status.update(label="Deliberation Complete", state="complete", expanded=False)
            
            st.subheader("Intelligence Briefing")
            st.markdown(response.text)
        else:
            st.error("Please enter a directive.")
else:
    st.warning("Please enter your API Key in the sidebar to begin.")
