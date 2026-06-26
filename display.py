"""
Data Display & Visualization Module
This module formats budget summaries, interactive maps, and itinerary documents
into a beautifully structured luxury presentation.
"""
# pyrefly: ignore [missing-import]
import streamlit as st
import pandas as pd

def render_budget_dashboard(total_cost: float, breakdown: dict):
    """
    Renders custom luxury-themed HTML cards showing total budget and category breakdowns.
    """
    # Total budget card with Gold / Dark theme styling
    st.html(f"""
<div class="budget-card">
    <div class="budget-title">Total Estimated Cost</div>
    <div class="budget-value">₹{total_cost:,.2f}</div>
</div>
""")
    
    # Build HTML table for detailed breakdown to bypass default Streamlit table aesthetics
    table_html = """<div style="margin-bottom: 20px;">
<table>
    <thead>
        <tr>
            <th>Expense Category</th>
            <th>Estimated Allocation (INR)</th>
        </tr>
    </thead>
    <tbody>"""
    for category, amount in breakdown.items():
        table_html += f"""
        <tr>
            <td>{category}</td>
            <td><strong>₹{amount:,.2f}</strong></td>
        </tr>"""
    table_html += """
    </tbody>
</table>
</div>"""
    st.html(table_html)

def render_interactive_map(destination: str, sights: list = None):
    """
    Centers and displays an interactive map with key points of interest if destination is recognized.
    Prioritizes sights parsed from Gemini, falling back to a pre-defined database if empty.
    """
    destination_lower = destination.strip().lower()
    df = None
    legend_items = []
    
    if sights and isinstance(sights, list):
        valid_markers = []
        for sight in sights:
            if isinstance(sight, dict) and "name" in sight and "latitude" in sight and "longitude" in sight:
                try:
                    lat = float(sight["latitude"])
                    lon = float(sight["longitude"])
                    valid_markers.append({
                        "name": sight["name"],
                        "latitude": lat,
                        "longitude": lon,
                        "description": sight.get("description", "")
                    })
                except (ValueError, TypeError):
                    continue
        if valid_markers:
            df = pd.DataFrame(valid_markers)
            legend_items = [f"<span>📍 <b>{m['name']}</b></span>" for m in valid_markers]
            
    if df is not None:
        st.markdown(f"### 📍 Interactive Exploration: {destination.title()}")
        st.map(df, latitude="latitude", longitude="longitude", size=24, use_container_width=True)
        legend_str = " | ".join(legend_items)
        st.markdown(f"<div style='font-size: 0.9rem; color: #CD7F32; text-align: center; margin-top: 5px;'>{legend_str}</div>", unsafe_allow_html=True)
    else:
        # Pre-defined database of coordinates for popular destinations
        places_db = {
            "goa": {
                "center": [15.2993, 73.81],
                "markers": [
                    {"name": "Baga Beach", "latitude": 15.5522, "longitude": 73.7516},
                    {"name": "Aguada Fort", "latitude": 15.4926, "longitude": 73.7736},
                    {"name": "Basilica of Bom Jesus", "latitude": 15.5009, "longitude": 73.9116},
                    {"name": "Anjuna Flea Market", "latitude": 15.5798, "longitude": 73.7385}
                ]
            },
            "manali": {
                "center": [32.2396, 77.1887],
                "markers": [
                    {"name": "Hadimba Temple", "latitude": 32.2479, "longitude": 77.1798},
                    {"name": "Solang Valley", "latitude": 32.3164, "longitude": 77.1610},
                    {"name": "Jogini Waterfall", "latitude": 32.2685, "longitude": 77.1901},
                    {"name": "Mall Road Manali", "latitude": 32.2439, "longitude": 77.1892}
                ]
            },
            "delhi": {
                "center": [28.6139, 77.2090],
                "markers": [
                    {"name": "Red Fort", "latitude": 28.6562, "longitude": 77.2410},
                    {"name": "Qutub Minar", "latitude": 28.5244, "longitude": 77.1855},
                    {"name": "India Gate", "latitude": 28.6129, "longitude": 77.2295},
                    {"name": "Lotus Temple", "latitude": 28.5535, "longitude": 77.2588}
                ]
            },
            "mumbai": {
                "center": [19.0760, 72.8777],
                "markers": [
                    {"name": "Gateway of India", "latitude": 18.9220, "longitude": 72.8347},
                    {"name": "Marine Drive", "latitude": 18.9436, "longitude": 72.8230},
                    {"name": "Elephanta Caves", "latitude": 18.9633, "longitude": 72.9315},
                    {"name": "Colaba Causeway", "latitude": 18.9224, "longitude": 72.8306}
                ]
            },
            "paris": {
                "center": [48.8566, 2.3522],
                "markers": [
                    {"name": "Eiffel Tower", "latitude": 48.8584, "longitude": 2.2945},
                    {"name": "Louvre Museum", "latitude": 48.8606, "longitude": 2.3376},
                    {"name": "Notre-Dame Cathedral", "latitude": 48.8530, "longitude": 2.3499},
                    {"name": "Arc de Triomphe", "latitude": 48.8738, "longitude": 2.2950}
                ]
            },
            "tokyo": {
                "center": [35.6762, 139.6503],
                "markers": [
                    {"name": "Senso-ji Temple", "latitude": 35.7148, "longitude": 139.7967},
                    {"name": "Tokyo Tower", "latitude": 35.6586, "longitude": 139.7454},
                    {"name": "Shibuya Crossing", "latitude": 35.6595, "longitude": 139.7005},
                    {"name": "Meiji Jingu Shrine", "latitude": 35.6764, "longitude": 139.6993}
                ]
            }
        }
        
        matched_key = None
        for key in places_db:
            if key in destination_lower:
                matched_key = key
                break
                
        if matched_key:
            data = places_db[matched_key]
            df = pd.DataFrame(data["markers"])
            
            st.markdown(f"### 📍 Interactive Exploration: {destination.title()}")
            st.map(df, latitude="latitude", longitude="longitude", size=24, use_container_width=True)
            
            # Legend styling
            legend_items = " | ".join([f"<span>📍 <b>{m['name']}</b></span>" for m in data["markers"]])
            st.markdown(f"<div style='font-size: 0.9rem; color: #CD7F32; text-align: center; margin-top: 5px;'>{legend_items}</div>", unsafe_allow_html=True)
        else:
            st.info("🗺️ Map Feature: Enter Goa, Manali, Delhi, Mumbai, Paris, or Tokyo to see detailed interactive hotspot pins.")

def render_itinerary(itinerary_md: str):
    """
    Renders generated itinerary markdown inside a luxury container.
    """
    st.markdown("### ✈️ Your Tailored Itinerary")
    st.markdown(itinerary_md)

def render_food_suggestions(food_list: list):
    """
    Renders culinary recommendations from the parsed itinerary in a luxury style.
    """
    if not food_list or not isinstance(food_list, list):
        return
        
    st.markdown("### 🍽️ Bespoke Culinary Recommendations")
    for item in food_list:
        if isinstance(item, dict) and "dish" in item:
            dish = item.get("dish", "")
            restaurant = item.get("restaurant", "Local eatery")
            description = item.get("description", "")
            
            st.html(f"""
<div style="background-color: #12141C; padding: 15px; border-radius: 8px; border-left: 3px solid #D4AF37; margin-bottom: 12px; border-top: 1px solid #2C2F36; border-right: 1px solid #2C2F36; border-bottom: 1px solid #2C2F36;">
    <span style="color: #D4AF37; font-weight: bold; font-size: 1.1rem; font-family: 'Times New Roman', Times, serif;">{dish}</span>
    <span style="color: #A9A9A9; font-size: 0.9rem;"> at <b>{restaurant}</b></span>
    <p style="margin: 5px 0 0 0; color: #E5E5E5; font-size: 0.95rem;">{description}</p>
</div>
""")

def render_budget_tips(tips_list: list, budget_tier: str):
    """
    Renders budget optimization tips in a styled layout.
    """
    if not tips_list or not isinstance(tips_list, list):
        return
        
    st.markdown("### 💡 AI-Curated Budget Optimization & Local Tips")
    for tip in tips_list:
        st.markdown(f"- {tip}")
