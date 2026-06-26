"""
AI Itinerary & Assistant Module
This module handles communication with the Google Gemini API to construct prompts,
generate detailed day-by-day itineraries, and power the chatbot assistant.
"""
import os

def build_prompt(destination: str, duration: int, budget_tier: str, mood: str, num_travelers: int = 1) -> str:
    """
    Combines user inputs into a structured prompt requesting a JSON-formatted response.
    """
    if num_travelers == 1:
        group_label = "Solo Traveler"
    elif num_travelers == 2:
        group_label = "Couple"
    else:
        group_label = f"Family / Group of {num_travelers} people"

    prompt = f"""You are a professional travel planning expert. Please design a day-by-day travel itinerary based on the following preferences:

Destination: {destination}
Duration: {duration} Days
Budget Category: {budget_tier}
Travel Mood/Style: {mood}
Travelers Group Dynamic: {group_label}

You must return a valid, single JSON object. Do not wrap the output in markdown block tags like ```json or anything else. Just return raw JSON.
The JSON object must have exactly the following structure:
{{
  "itinerary": "A detailed day-by-day travel plan formatted in beautiful Markdown (using headings, bold text, lists). It must contain morning, afternoon, evening activities, hotel options (specifically accommodating a {group_label}), and transit recommendations suited to the '{budget_tier}' tier and group size.",
  "weather": {{
    "season": "Name of the travel season for these dates at the destination",
    "temp": "Average temperature range",
    "condition": "General sky/climate conditions",
    "packing": "Specific clothing recommendations"
  }},
  "sights": [
    {{
      "name": "Name of primary sight or attraction",
      "latitude": 12.3456,
      "longitude": 78.9012,
      "description": "Short summary of why it fits the '{mood}' style"
    }}
  ],
  "food": [
    {{
      "dish": "Dish name or culinary style",
      "restaurant": "Recommended local eatery name matching the '{budget_tier}' tier",
      "description": "Short culinary description"
    }}
  ],
  "budget_tips": [
    "Location-specific tip 1 to optimize costs in {destination}",
    "Location-specific tip 2",
    "Location-specific tip 3"
  ]
}}

Ensure the coordinates (latitude and longitude) are real, accurate, and correspond exactly to the sights in {destination}. Provide between 3 to 6 key sights.
"""
    return prompt

def generate_itinerary(api_key: str, prompt: str) -> str:
    """
    Initializes the Gemini Client and calls the model to generate the itinerary.
    Includes a fallback sequence if the primary model is experiencing high demand (503).
    """
    import os
    if not api_key and "GEMINI_API_KEY" not in os.environ:
        raise ValueError("Missing Gemini API Key. Please provide a key to proceed.")
        
    models_to_try = ['gemini-2.5-flash', 'gemini-1.5-flash', 'gemini-2.0-flash']
    last_error = None
    
    try:
        # pyrefly: ignore [missing-import]
        from google import genai
        # pyrefly: ignore [missing-import]
        from google.genai import types
        client = genai.Client(api_key=api_key) if api_key else genai.Client()
        
        for model_name in models_to_try:
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json"
                    )
                )
                return response.text
            except Exception as e:
                last_error = e
                # Attempt next fallback model
                continue
        if last_error:
            raise last_error
            
    except ImportError:
        try:
            # pyrefly: ignore [missing-import]
            import google.generativeai as legacy_genai
            if api_key:
                legacy_genai.configure(api_key=api_key)
            elif "GEMINI_API_KEY" in os.environ:
                legacy_genai.configure(api_key=os.environ["GEMINI_API_KEY"])
            
            generation_config = {"response_mime_type": "application/json"}
            legacy_models = ['gemini-1.5-flash', 'gemini-1.5-pro']
            
            for model_name in legacy_models:
                try:
                    model = legacy_genai.GenerativeModel(model_name, generation_config=generation_config)
                    response = model.generate_content(prompt)
                    return response.text
                except Exception as e:
                    last_error = e
                    continue
            if last_error:
                raise last_error
        except Exception as e:
            raise ImportError(f"Required library 'google-genai' or 'google-generativeai' not configured properly. Error: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"Error calling Gemini API: {str(e)}")

def chat_response(api_key: str, context: str, user_message: str, chat_history: list) -> str:
    """
    Generates a response from the AI trip assistant chatbot, maintaining the travel context.
    Includes a fallback sequence if the primary model is experiencing high demand (503).
    """
    import os
    if not api_key and "GEMINI_API_KEY" not in os.environ:
        return "Bespoke assistant is offline: Please provide a valid Gemini API Key to chat."
        
    models_to_try = ['gemini-2.5-flash', 'gemini-1.5-flash', 'gemini-2.0-flash']
    last_error = None
    
    try:
        # pyrefly: ignore [missing-import]
        from google import genai
        client = genai.Client(api_key=api_key) if api_key else genai.Client()
        
        system_instruction = f"""You are a helpful, friendly local travel assistant for a trip to the generated destination.
Here is the context of the user's generated trip itinerary:
{context}

Answer the user's questions about this itinerary, suggest alternative locations, give tips on what to pack, local customs, safety tips, or transit options.
Keep your responses helpful, concise (no more than 2-3 paragraphs), and maintain a luxury-tier travel advisor tone.
"""
        
        # Build prompt from conversation history
        full_prompt = f"{system_instruction}\n\nConversation History:\n"
        for role, text in chat_history:
            full_prompt += f"{role.capitalize()}: {text}\n"
        full_prompt += f"User: {user_message}\nAssistant:"
        
        for model_name in models_to_try:
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=full_prompt
                )
                return response.text
            except Exception as e:
                last_error = e
                continue
        if last_error:
            raise last_error
            
    except ImportError:
        try:
            # pyrefly: ignore [missing-import]
            import google.generativeai as legacy_genai
            if api_key:
                legacy_genai.configure(api_key=api_key)
            elif "GEMINI_API_KEY" in os.environ:
                legacy_genai.configure(api_key=os.environ["GEMINI_API_KEY"])
                
            legacy_models = ['gemini-1.5-flash', 'gemini-1.5-pro']
            system_prompt = f"System instruction: You are a helpful local travel assistant. Itinerary Context: {context}\n\n"
            full_prompt = system_prompt + "\n".join([f"{role}: {text}" for role, text in chat_history]) + f"\nUser: {user_message}\nAssistant:"
            
            for model_name in legacy_models:
                try:
                    model = legacy_genai.GenerativeModel(model_name)
                    response = model.generate_content(full_prompt)
                    return response.text
                except Exception as e:
                    last_error = e
                    continue
            if last_error:
                return f"Chat assistant connection error: {str(last_error)}"
        except Exception as e:
            return f"Chat assistant connection error: {str(e)}"
    except Exception as e:
        return f"Chat assistant connection error: {str(e)}"
