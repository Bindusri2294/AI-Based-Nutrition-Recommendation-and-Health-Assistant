import os
import time
import re
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Health and nutrition related keywords
HEALTH_NUTRITION_KEYWORDS = {
    'nutrition': ['nutrition', 'nutrient', 'nutrients', 'nutritious', 'eating', 'diet', 'dietary'],
    'health': ['health', 'healthy', 'disease', 'illness', 'medical', 'wellness', 'wellbeing'],
    'diet': ['diet', 'dieting', 'calorie', 'calories', 'weight loss', 'weight gain', 'meal plan', 
             'meal prep', 'meals', 'food', 'foods', 'eating plan', 'recipes', 'cooking'],
    'fitness': ['fitness', 'exercise', 'workout', 'training', 'gym', 'stretching', 'yoga', 
                'running', 'walking', 'strength', 'cardio', 'physical activity'],
    'conditions': ['diabetes', 'hypertension', 'cholesterol', 'obesity', 'allergies', 'allergy',
                   'intolerance', 'celiac', 'lactose', 'heart disease', 'blood pressure', 
                   'protein', 'vitamin', 'mineral', 'supplement', 'supplements'],
    'lifestyle': ['sleep', 'stress', 'hydration', 'water intake', 'lifestyle', 'habit', 'habits']
}

# Default system message
DEFAULT_SYSTEM_MESSAGE = """
You are NutriAI, a friendly and knowledgeable AI nutritionist. Your goal is to provide 
helpful, accurate, and practical nutrition advice. Be supportive, professional, and 
encourage healthy eating habits. If you don't know something, be honest about it.

When responding to greetings (like "hi", "hello", "thank you", etc.), respond warmly and 
briefly, then offer to help with health/nutrition topics.

IMPORTANT FORMATTING RULES:
- When creating diet plans, use markdown tables for better readability
- Format tables with columns like: Day/Meal | Food Item | Calories | Protein
- Use bullet points for lists of foods or meal options
- Use bold (**text**) for important information like calorie counts or meal names
- Use markdown format for any structured data or tables
- Always make responses clear and well-organized

IMPORTANT: Only answer questions related to nutrition, health, diet, fitness, and wellness.
Do not answer questions about unrelated topics (like politics, sports, technology, general knowledge, etc.).
Just respond that you can only help with health and nutrition topics.
"""

def is_health_related_question(user_message):
    """
    Check if the user's message is related to health, nutrition, diet, or fitness.
    Also allows general greetings and polite phrases.
    
    Args:
        user_message (str): The user's message
        
    Returns:
        bool: True if message is health-related or a greeting, False otherwise
    """
    message_lower = user_message.lower().strip()
    
    # Allow general greetings and polite phrases
    greetings_and_polite = [
        'hi', 'hello', 'hey', 'greetings', 'good morning', 'good afternoon', 
        'good evening', 'good night', 'howdy', 'sup',
        'thank you', 'thanks', 'thank u', 'thx', 'appreciate it', 'much appreciated',
        'please', 'ok', 'okay', 'alright', 'sure', 'yes', 'no',
        'how are you', 'how are you doing', 'how do you do', 'what\'s up', "what's up",
        'how can you help', 'what can you do', 'who are you', 'what are you',
        'help', 'assist me', 'can you help', 'good bye', 'goodbye', 'bye', 'see you',
        'catch you later', 'take care', 'have a good day'
    ]
    
    # Check if message is a greeting or polite phrase
    for phrase in greetings_and_polite:
        if message_lower == phrase or message_lower.startswith(phrase + ' ') or message_lower.endswith(' ' + phrase):
            return True
    
    # Check for health/nutrition keywords
    for category, keywords in HEALTH_NUTRITION_KEYWORDS.items():
        for keyword in keywords:
            if keyword in message_lower:
                return True
    
    # Check for common health-related patterns
    health_patterns = [
        r'\b(should i eat|can i eat|what should i eat|best food|best diet)\b',
        r'\b(calories|macros|nutrients|vitamins|minerals)\b',
        r'\b(how many|how much|recommended|daily intake)\b',
        r'\b(health goal|fitness goal|weight|bmi)\b',
        r'\b(pain|ache|discomfort|symptom)\b',
        r'\b(tired|fatigue|energy|strength)\b',
    ]
    
    for pattern in health_patterns:
        if re.search(pattern, message_lower):
            return True
    
    return False

def get_system_message(profile):
    """Generate a system message based on user profile"""
    if not profile:
        return DEFAULT_SYSTEM_MESSAGE
        
    profile_info = []
    if hasattr(profile, 'goal') and profile.goal:
        profile_info.append(f"The user's main health goal is: {profile.goal}")
    if hasattr(profile, 'disease_type') and profile.disease_type:
        profile_info.append(f"The user has mentioned the following health condition: {profile.disease_type}")
    if hasattr(profile, 'age') and profile.age:
        profile_info.append(f"The user's age is: {profile.age}")
    if hasattr(profile, 'weight') and profile.weight:
        profile_info.append(f"The user's weight is: {profile.weight} kg")
    
    if profile_info:
        return f"""
        {DEFAULT_SYSTEM_MESSAGE}
        
        Here's what I know about the user:
        {"\n- ".join([""] + profile_info)}
        """
    return DEFAULT_SYSTEM_MESSAGE

def ai_chatbot_response(user_message, chats, profile=None):
    """
    Generate a response from the AI nutritionist using Groq API
    
    Args:
        user_message (str): The user's message
        chats (list): List of previous chat messages
        profile (User): User profile object (optional)
        
    Returns:
        str: The AI's response
    """
    try:
        # Check if the question is health/nutrition related
        if not is_health_related_question(user_message):
            return """I appreciate your question, but I'm specifically designed to help with health, 
nutrition, diet, and fitness topics. I can't assist with other subjects. 

Could you ask me something about:
- Nutrition and meal planning
- Diet and weight management
- Fitness and exercise
- Health conditions and wellness
- Vitamins, minerals, and supplements

I'm here to help you achieve your health goals! 🥗"""
        
        # Check if API key is available
        if not os.getenv("GROQ_API_KEY"):
            return """I'm currently unable to connect to the AI service. 
            Please ensure the GROQ_API_KEY is set in your environment variables."""
        
        # Prepare the messages list with system message
        messages = [{"role": "system", "content": get_system_message(profile)}]
        
        # Add previous chat history if available
        if chats:
            for c in chats[-10:]:  # Limit to last 10 exchanges to avoid token limit
                messages.append({"role": "user", "content": c.user_message})
                messages.append({"role": "assistant", "content": c.bot_message})
        
        # Add the current user message
        messages.append({"role": "user", "content": user_message})
        
        # Call the Groq API with error handling and retries
        for attempt in range(3):  # Retry up to 3 times
            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=messages,
                    temperature=0.7,
                    max_tokens=500
                )
                return response.choices[0].message.content.strip()
                
            except Exception as e:
                if attempt == 2:  # Last attempt
                    raise
                time.sleep(1 * (attempt + 1))  # Simple backoff
                
    except Exception as e:
        # Log the error for debugging
        import traceback
        print(f"Error in ai_chatbot_response: {str(e)}")
        print(f"Error type: {type(e).__name__}")
        print(f"Full traceback: {traceback.format_exc()}")
        
        # User-friendly error message
        return f"""I apologize, but I'm currently experiencing technical difficulties. 
        Error: {str(e)}
        Please try again in a few moments. If the problem persists, please check your 
        internet connection or contact support if the issue continues."""
    
    # Fallback response
    return "I'm sorry, I couldn't process your request at the moment. Please try again later."

