# Voynara | Luxury Travel Planner

Voynara is a bespoke travel planning application designed to take the friction out of organizing trips. Built with Python and Streamlit, it uses Google Gemini to draft custom day-by-day itineraries based on your destination, travel duration, mood, and budget tier.

Unlike generic planners, the app features a custom cost calculator that dynamically estimates travel expenses. It handles double-occupancy room math for couples/families, applies ride-sharing discounts for group transport, maps out coordinates on an interactive map, and recommends local dishes to try.

---

## Key Features

* **Bespoke Itinerary Generation:** Tailored day-by-day travel plans created dynamically using the Gemini API.
* **Smart Budget Estimator:** 
  * Separates fixed roundtrip flight costs (automatically detecting domestic vs. international flights) from daily stay costs.
  * Adjusts hotel room counts based on double-occupancy rules for groups and families.
  * Incorporates group taxi/transportation discount rates.
* **Interactive Sightseeing Map:** Centers and maps out recommended attractions dynamically from coordinate data.
* **Local Culinary Guides:** Recommends local dishes and matching eateries based on your selected budget tier.
* **Exportable Guides:** Compiles the complete plan, budget tips, weather advice, and food recommendations into a single, cohesive Markdown file for offline use.
* **Luxury-themed UI:** Styled with a premium dark charcoal and gold aesthetic.

---

## Tech Stack

* **Frontend/Interface:** [Streamlit](https://streamlit.io/)
* **AI/LLM Engine:** Google Gemini (`google-genai` SDK)
* **Data Processing:** Pandas
* **Environment:** Python 3.12+

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <YOUR_GITHUB_REPOSITORY_URL>
   cd "Travel Planner"
   ```

2. **Install the required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get a Gemini API Key:**
   * Create an API key at [Google AI Studio](https://aistudio.google.com/).
   * Either set it as an environment variable:
     ```bash
     # Windows (Command Prompt)
     set GEMINI_API_KEY=your_api_key_here
     
     # Windows (PowerShell)
     $env:GEMINI_API_KEY="your_api_key_here"
     ```
   * Or simply paste it directly into the text input box in the application's sidebar.

4. **Launch the application:**
   ```bash
   streamlit run app.py
   ```

---

## Deployment (Using GitHub Only)

You can deploy this application for free using **Streamlit Community Cloud**, which connects directly to your GitHub repository.

### Step 1: Push Code to GitHub
1. Create a new repository on GitHub.
2. Push this project folder to your repository:
   ```bash
   git init
   git add .
   git commit -m "Initial commit of Voynara Travel Planner"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Community Cloud
1. Go to [Streamlit Share](https://share.streamlit.io/).
2. Log in using your GitHub account.
3. Click on the **New app** (or **Create app**) button.
4. Select your repository (`Voynara-Travel-Planner` or whatever you named it), branch (`main`), and set the main file path to `app.py`.
5. Click **Deploy!** Your app will be live in a couple of minutes.

### Step 3: Setup Gemini API Key
To let the app use your Gemini API Key automatically without requiring users to input it every time:
1. Go to your app dashboard on Streamlit Community Cloud.
2. Click the **Settings** button (gear icon) in the bottom right corner of your app.
3. Go to the **Secrets** tab.
4. Add your API key in TOML format:
   ```toml
   GEMINI_API_KEY = "your-actual-gemini-api-key-here"
   ```
5. Click **Save**. The app will automatically reboot and read the key from the environment.

*Note: If you leave the Secrets empty, users can still enter their own Gemini API key manually in the sidebar (with the **Show API Key** option enabled to easily view it).*

