import os
from spitch import Spitch

# Set up Spitch client
os.environ["SPITCH_API_KEY"] = ""  # Replace with your actual key or .env
client = Spitch()

# Expandable FAQ list (English)
faq_db = {
    "hi": "hello. how may I help you",
    "what are your opening hours": "Our support team is available 24/7 to assist you.",
    "how can i reset my password": "To reset your password, click on 'Forgot Password' on the login page and follow the instructions.",
    "do you ship internationally": "Yes, we offer international shipping to most countries.",
    "how long does delivery take": "Delivery usually takes 3-5 business days depending on your location.",
    "can i track my order": "Yes, you will receive a tracking link via email once your order ships.",
    "what payment methods do you accept": "We accept credit cards, debit cards, PayPal, and bank transfers.",
    "how can i contact support": "You can reach us via the contact form on our website or by emailing support@example.com.",
    "what is your return policy": "We offer a 30-day return policy on all products in original condition.",
    "how can i update my account information": "Log in to your account and navigate to 'Account Settings' to update your information.",
    "do you offer discounts for students": "Yes, students get 15% off. Sign up with your school email to qualify.",
    "is there a mobile app available": "Yes, our mobile app is available on both Android and iOS platforms.",
    "what languages do you support": "Our platform supports English, Yoruba, Igbo, Hausa, and more coming soon."
}


def translate(text, source_lang, target_lang):
    translation = client.text.translate(
        text=text,
        source=source_lang,
        target=target_lang,
    )
    return translation.text.lower()


def get_response(user_input):
    # Normalize input for matching
    normalized = user_input.strip().lower()
    for question, answer in faq_db.items():
        if question in normalized:
            return answer
    return "I'm sorry, I didn't understand that. Could you please rephrase or ask a different question?"


def main():
    print("Welcome to Multilingual Support Chatbot!")
    source_lang = input("Enter your language code (e.g., 'yo' for Yoruba, 'ig' for Igbo, etc.): ")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # Translate to English for matching
        input_en = translate(user_input, source_lang, "en")

        # Get English response
        response_en = get_response(input_en)

        # Translate back to user's language
        response_user_lang = translate(response_en, "en", source_lang)
        print(f"Bot: {response_user_lang}")


if __name__ == "__main__":
    main()
