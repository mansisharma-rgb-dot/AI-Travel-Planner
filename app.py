"""
Voynara | Luxury Travel Planner
Main entry point for the Streamlit web application.
"""
# pyrefly: ignore [missing-import]
import streamlit as st
import datetime
import os
import importlib
import budget
import planner
import display
importlib.reload(budget)
importlib.reload(planner)
importlib.reload(display)

# Page Configuration
st.set_page_config(
    page_title="Voynara | Luxury Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Luxury CSS Injection (Dark charcoal backgrounds, Gold accents, Times New Roman fonts)
st.markdown("""
<style>
/* Main application backgrounds */
.stApp, [data-testid="stAppViewContainer"] {
    background-color: #0B0C10 !important;
    color: #E5E5E5 !important;
    font-family: 'Times New Roman', Times, serif !important;
}

/* Heading Styling */
h1, h2, h3, .luxury-header {
    font-family: 'Times New Roman', Times, serif !important;
    color: #D4AF37 !important;
    font-weight: 700;
    letter-spacing: 1px;
}

/* Sidebar override */
[data-testid="stSidebar"] {
    background-color: #12141C !important;
    border-right: 1px solid #D4AF37 !important;
}

[data-testid="stSidebar"] label {
    color: #D4AF37 !important;
    font-family: 'Times New Roman', Times, serif !important;
    font-weight: 500;
}

/* Input Fields overrides */
.stTextInput input, .stNumberInput input, .stSelectbox select, .stDateInput input {
    background-color: #1E222B !important;
    color: #E5E5E5 !important;
    border: 1px solid #D4AF37 !important;
    border-radius: 4px;
}

/* Buttons styling */
div.stButton > button {
    background-color: transparent !important;
    color: #D4AF37 !important;
    border: 2px solid #D4AF37 !important;
    padding: 10px 28px !important;
    border-radius: 4px !important;
    font-family: 'Times New Roman', Times, serif !important;
    font-weight: bold !important;
    font-size: 16px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.1) !important;
    width: 100%;
    margin-top: 15px;
}

div.stButton > button:hover {
    background-color: #D4AF37 !important;
    color: #0B0C10 !important;
    box-shadow: 0 4px 20px rgba(212, 175, 55, 0.4) !important;
    border-color: #D4AF37 !important;
}

/* Custom Tabs styling */
button[data-baseweb="tab"] {
    font-family: 'Times New Roman', Times, serif !important;
    color: #E5E5E5 !important;
    font-size: 1.1rem !important;
    padding: 12px 20px !important;
    background-color: transparent !important;
    border: none !important;
}

button[aria-selected="true"] {
    color: #D4AF37 !important;
    border-bottom: 2px solid #D4AF37 !important;
    font-weight: bold !important;
}

/* Luxury Cards for totals */
.budget-card {
    background: linear-gradient(135deg, #1C1F26 0%, #12141A 100%);
    border: 1px solid #D4AF37;
    border-radius: 8px;
    padding: 24px;
    margin-bottom: 24px;
    text-align: center;
    box-shadow: 0 4px 25px rgba(0,0,0,0.5);
}

.budget-title {
    font-family: 'Times New Roman', Times, serif;
    font-size: 0.9rem;
    color: #A9A9A9;
    margin-bottom: 8px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.budget-value {
    font-family: 'Times New Roman', Times, serif;
    font-size: 2.8rem;
    font-weight: bold;
    color: #D4AF37;
}

/* Table styling for breakdown */
table {
    width: 100%;
    border-collapse: collapse;
    margin: 20px 0;
    font-family: 'Times New Roman', Times, serif;
    background-color: #12141C;
    border: 1px solid #2C2F36;
}

th {
    background-color: #1C1F26;
    color: #D4AF37 !important;
    font-family: 'Times New Roman', Times, serif;
    font-weight: 600;
    text-align: left;
    padding: 14px;
    border-bottom: 2px solid #D4AF37;
}

td {
    padding: 14px;
    border-bottom: 1px solid #2C2F36;
    color: #E5E5E5;
}

tr:hover {
    background-color: rgba(212, 175, 55, 0.05);
}

/* Chat boxes */
.stChatMessage {
    background-color: #12141C !important;
    border: 1px solid #2C2F36 !important;
    border-radius: 8px !important;
}

/* Hide streamlit default branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown("<h1 style='text-align: center; margin-top: -30px;'>V O Y N A R A</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #D4AF37; font-family: \"Times New Roman\", Times, serif; font-size: 1.1rem; letter-spacing: 4px; text-transform: uppercase; margin-bottom: 30px;'>Bespoke Travel Planner & Assistant</p>", unsafe_allow_html=True)

# ----------------- SIDEBAR CONTROLS -----------------
st.sidebar.markdown("<h2 style='text-align: center; font-family: \"Times New Roman\", Times, serif; color: #D4AF37;'>PREFERENCES</h2>", unsafe_allow_html=True)

# Gemini API Key Setup
env_key = os.environ.get("GEMINI_API_KEY", "")
show_key = st.sidebar.checkbox("Show API Key", value=True)
api_key_input = st.sidebar.text_input(
    "Gemini API Key",
    value=env_key,
    type="default" if show_key else "password",
    help="Enter your Gemini API key. If empty, the app will use the environment variable."
)
api_key = api_key_input.strip() if api_key_input else None

# Travel Details Input
destination = st.sidebar.text_input("Where to?", placeholder="e.g. Goa, Manali, Paris", value="Goa")

col_days, col_people = st.sidebar.columns(2)
with col_days:
    duration = st.sidebar.number_input("Days", min_value=1, max_value=14, value=3)
with col_people:
    num_travelers = st.sidebar.number_input("Travelers", min_value=1, max_value=10, value=1, step=1)

travel_date = st.sidebar.date_input("Start Date", value=datetime.date.today() + datetime.timedelta(days=1))

# Budget Setup
budget_tier = st.sidebar.selectbox("Budget Tier", options=["Budget", "Moderate", "Luxury"], index=1)
user_budget_limit = st.sidebar.number_input("Your Budget Limit (₹)", min_value=1000, value=20000, step=1000)

# Mood/Style Selector
mood = st.sidebar.selectbox("Travel Mood", options=["Adventure", "Relaxation", "Nature", "Spiritual", "Luxury", "Photography"], index=0)

# Submit button
generate_clicked = st.sidebar.button("Generate Bespoke Plan")

# Initialize Session State values to persist variables across reruns (such as chatbot entries)
if "itinerary_data" not in st.session_state:
    st.session_state.itinerary_data = None
if "estimated_cost" not in st.session_state:
    st.session_state.estimated_cost = 0.0
if "breakdown" not in st.session_state:
    st.session_state.breakdown = {}
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "weather_data" not in st.session_state:
    st.session_state.weather_data = {}
if "last_destination" not in st.session_state:
    st.session_state.last_destination = ""

# Helper to estimate seasonal weather locally
def estimate_seasonal_weather(date_selected):
    month = date_selected.month
    if month in [12, 1, 2]:
        return {
            "season": "Winter / Cool Dry Season",
            "temp": "15°C - 24°C",
            "condition": "Pleasant, clear skies with cool evenings.",
            "packing": "Light jackets or cardigans, full-sleeve shirts, sunglasses, and good walking shoes."
        }
    elif month in [3, 4, 5]:
        return {
            "season": "Summer / Pre-Monsoon",
            "temp": "28°C - 38°C",
            "condition": "Warm, sunny, and highly vibrant.",
            "packing": "Breathable cottons/linens, swimwear, sunscreen (SPF 50+), hats, and sunglasses."
        }
    elif month in [6, 7, 8, 9]:
        return {
            "season": "Monsoon / Rainy Season",
            "temp": "23°C - 30°C",
            "condition": "Frequent showers with lush green landscapes.",
            "packing": "Quick-dry clothing, umbrella, raincoat, waterproof shoes, and insect repellent."
        }
    else: # 10, 11
        return {
            "season": "Post-Monsoon / Autumn",
            "temp": "20°C - 28°C",
            "condition": "Breezy and pleasant with clear atmosphere.",
            "packing": "Comfortable activewear, light cotton clothing, light wraps for evenings."
        }

# ----------------- LOGIC TRIGGERS -----------------
if generate_clicked:
    if not destination.strip():
        st.error("Please enter a valid destination to begin planning.")
    elif not api_key and "GEMINI_API_KEY" not in os.environ:
        st.warning("🔑 Gemini API Key is required. Please input a key in the sidebar text field or set the GEMINI_API_KEY environment variable.")
        st.session_state.itinerary_data = None
        st.session_state.chat_history = []
    else:
        st.session_state.last_destination = destination
        
        # 1. Calculate Estimated Budget Breakdown (Hardcoded math)
        est_total = budget.estimate_total_cost(duration, budget_tier, destination, num_travelers)
        st.session_state.estimated_cost = est_total
        st.session_state.breakdown = budget.get_expense_breakdown(est_total, budget_tier, destination, duration, num_travelers)
        
        # 2. Determine Weather details based on selected date
        fallback_weather = estimate_seasonal_weather(travel_date)
        st.session_state.weather_data = fallback_weather
        
        # 3. Build Prompt and Request Gemini AI itinerary
        with st.spinner(f"Curating your bespoke {duration}-day {mood} itinerary for {destination}..."):
            ai_prompt = planner.build_prompt(destination, duration, budget_tier, mood, num_travelers)
            try:
                plan_text = planner.generate_itinerary(api_key, ai_prompt)
                
                # Parse JSON
                import json
                try:
                    cleaned_text = plan_text.strip()
                    if cleaned_text.startswith("```json"):
                        cleaned_text = cleaned_text[7:]
                    elif cleaned_text.startswith("```"):
                        cleaned_text = cleaned_text[3:]
                    if cleaned_text.endswith("```"):
                        cleaned_text = cleaned_text[:-3]
                    cleaned_text = cleaned_text.strip()
                    
                    parsed_data = json.loads(cleaned_text)
                    st.session_state.itinerary_data = parsed_data
                except Exception as parse_err:
                    st.session_state.itinerary_data = {
                        "itinerary": plan_text,
                        "weather": fallback_weather,
                        "sights": [],
                        "food": [],
                        "budget_tips": budget.get_budget_optimization_tips(budget_tier)
                    }
                    
                # Reset Chat History for the new destination
                st.session_state.chat_history = []
            except Exception as e:
                err_msg = str(e)
                if "429" in err_msg or "RESOURCE_EXHAUSTED" in err_msg:
                    st.error("🚨 **Gemini API Rate Limit Exceeded (429 Resource Exhausted)**")
                    st.info("""
                    Your API Key has hit its limit on the free tier of Google AI Studio.
                    
                    **How to resolve this:**
                    1. **Wait 30-60 seconds**: The free tier restricts calls per minute. Waiting a brief moment and clicking **Generate Bespoke Plan** again usually resolves it.
                    2. **Use a different API Key**: You can create another key at [Google AI Studio](https://aistudio.google.com/) and paste it in the sidebar.
                    3. **Check your project status**: If you've reached the daily maximum of 1,500 requests, you will need to wait until the next day or switch projects.
                    """)
                else:
                    st.error(f"Failed to generate plan: {err_msg}")

# ----------------- VIEW DISPLAY -----------------
if st.session_state.itinerary_data:
    # Setup luxury tabs
    tab_itinerary, tab_budget, tab_map, tab_weather, tab_chat = st.tabs([
        "👑 Bespoke Itinerary",
        "📊 Budget Breakdown",
        "📍 Interactive Map",
        "🌤️ Weather & Packing",
        "💬 AI Trip Assistant"
    ])
    
    # Compile a beautiful download document
    dest_title = st.session_state.last_destination.title()
    itinerary_md = st.session_state.itinerary_data.get("itinerary", "")
    
    # Build additional sections for download to make it premium
    download_content = f"# Voynara Luxury Itinerary: {dest_title}\n\n"
    download_content += itinerary_md + "\n\n"
    
    w_info = st.session_state.itinerary_data.get("weather")
    if w_info and isinstance(w_info, dict):
        download_content += "## 🌤️ Weather & Packing Details\n"
        download_content += f"- **Season**: {w_info.get('season', 'N/A')}\n"
        download_content += f"- **Temperature**: {w_info.get('temp', 'N/A')}\n"
        download_content += f"- **Conditions**: {w_info.get('condition', 'N/A')}\n"
        download_content += f"- **Suggested Packing**: {w_info.get('packing', 'N/A')}\n\n"
        
    food_list = st.session_state.itinerary_data.get("food", [])
    if food_list:
        download_content += "## 🍽️ Culinary Recommendations\n"
        for item in food_list:
            if isinstance(item, dict):
                dish = item.get("dish", "")
                restaurant = item.get("restaurant", "")
                desc = item.get("description", "")
                download_content += f"- **{dish}** at *{restaurant}*: {desc}\n"
        download_content += "\n"
        
    tips_list = st.session_state.itinerary_data.get("budget_tips", [])
    if tips_list:
        download_content += "## 💡 Budget Optimization Tips\n"
        for tip in tips_list:
            download_content += f"- {tip}\n"

    # 1. Itinerary Tab
    with tab_itinerary:
        # Download button
        st.download_button(
            label="💾 Download Itinerary (Markdown)",
            data=download_content,
            file_name=f"{st.session_state.last_destination.lower().replace(' ', '_')}_itinerary.md",
            mime="text/markdown"
        )
        display.render_itinerary(itinerary_md)
        
    # 2. Budget Tab
    with tab_budget:
        st.markdown("### 🏷️ Travel Cost Estimator")
        
        # Display the custom total & breakdown tables
        display.render_budget_dashboard(st.session_state.estimated_cost, st.session_state.breakdown)
        
        # Check limit against estimated cost
        diff = user_budget_limit - st.session_state.estimated_cost
        
        st.markdown("### 💡 Budget Optimization & Cost Advice")
        if diff >= 0:
            st.success(f"🎉 Great news! Your budget limit (₹{user_budget_limit:,.2f}) covers the estimated trip cost (₹{st.session_state.estimated_cost:,.2f}) with a buffer of ₹{diff:,.2f} left over.")
        else:
            st.warning(f"⚠️ Notice: The estimated cost for a standard '{budget_tier}' tier trip (₹{st.session_state.estimated_cost:,.2f}) exceeds your preferred budget limit of ₹{user_budget_limit:,.2f} by ₹{abs(diff):,.2f}. Consider modifying the budget tier to 'Budget' or decreasing duration.")
            
        # Display Food suggestions
        display.render_food_suggestions(st.session_state.itinerary_data.get("food", []))
        
        # Display Budget tips
        display.render_budget_tips(st.session_state.itinerary_data.get("budget_tips", []), budget_tier)
        
        # Display hardcoded tips for this tier as additional helpful info
        st.markdown("**General Budget Optimization Tips:**")
        fallback_tips = budget.get_budget_optimization_tips(budget_tier)
        for tip in fallback_tips:
            st.markdown(f"- {tip}")
            
    # 3. Interactive Map Tab
    with tab_map:
        display.render_interactive_map(st.session_state.last_destination, st.session_state.itinerary_data.get("sights", []))
        
    # 4. Weather & Packing Tab
    with tab_weather:
        w = st.session_state.itinerary_data.get("weather")
        if not w or not isinstance(w, dict):
            w = st.session_state.weather_data
            
        st.markdown(f"### 🌤️ Weather Conditions for {st.session_state.last_destination.title()} in {travel_date.strftime('%B')}")
        
        col_w1, col_w2 = st.columns(2)
        with col_w1:
            st.html(f"""
<div style="background-color: #12141C; padding: 20px; border-radius: 8px; border: 1px solid #D4AF37; margin-bottom: 20px; border-top: 1px solid #2C2F36; border-right: 1px solid #2C2F36; border-bottom: 1px solid #2C2F36;">
    <h4 style="color: #D4AF37; margin-top:0; font-family: 'Times New Roman', Times, serif; font-weight: 600;">Climate Overview</h4>
    <p><b>Season:</b> {w.get('season', 'Unspecified')}</p>
    <p><b>Expected Temp:</b> {w.get('temp', 'Variable')}</p>
    <p><b>Condition:</b> {w.get('condition', 'Check local reports')}</p>
</div>
""")            
        with col_w2:
            st.html(f"""
<div style="background-color: #12141C; padding: 20px; border-radius: 8px; border: 1px solid #D4AF37; margin-bottom: 20px; border-top: 1px solid #2C2F36; border-right: 1px solid #2C2F36; border-bottom: 1px solid #2C2F36;">
    <h4 style="color: #D4AF37; margin-top:0; font-family: 'Times New Roman', Times, serif; font-weight: 600;">Suggested Packing List</h4>
    <p>{w.get('packing', 'General travel essentials')}</p>
</div>
""")           
    # 5. AI Assistant Tab (Chatbot)
    with tab_chat:
        st.markdown("### 💬 Bespoke Travel Concierge")
        st.markdown("Ask anything about your trip to the generated destination (e.g. food options, safety tips, museum fees).")
        
        # Display Chat History
        for role, text in st.session_state.chat_history:
            with st.chat_message(role):
                st.markdown(text)
                
        # Handle chat input
        if chat_input := st.chat_input("Ask your concierge..."):
            # Display user message
            with st.chat_message("user"):
                st.markdown(chat_input)
            st.session_state.chat_history.append(("user", chat_input))
            
            # Generate and display assistant reply
            with st.spinner("Concierge is typing..."):
                reply = planner.chat_response(api_key, itinerary_md, chat_input, st.session_state.chat_history[:-1])
            with st.chat_message("assistant"):
                st.markdown(reply)
            st.session_state.chat_history.append(("assistant", reply))
else:
    # Showcase screen if no itinerary has been requested yet
    st.html("""
<div style="text-align: center; margin-top: 50px; padding: 40px; background: linear-gradient(135deg, #1C1F26 0%, #0B0C10 100%); border: 1px solid #D4AF37; border-radius: 12px; box-shadow: 0 4px 30px rgba(0,0,0,0.6);">
    <h2 style="font-family: 'Times New Roman', Times, serif; color: #D4AF37; font-size: 2.2rem; margin-bottom: 15px;">Your Bespoke Travel Experience Awaits</h2>
    <p style="color: #A9A9A9; font-size: 1.1rem; line-height: 1.6; max-width: 700px; margin: 0 auto 30px;">
        Configure your destination, duration, mood, and budget preferences in the panel. Our artificial intelligence, combined with precise local financial breakdowns, will draft an elegant, tailored travel plan for you.
    </p>
    <div style="font-size: 3rem; color: #D4AF37;">🧭</div>
</div>
""")
