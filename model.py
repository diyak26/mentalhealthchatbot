from textblob import TextBlob 
import random

# --- Categories & keywords ---
categories = {
    "stress": ["stressed", "pressure", "workload", "tired", "exhausted", "anxious"],
    "sadness": ["sad", "lonely", "upset", "depressed", "cry", "worthless"],
    "anger": ["angry", "mad", "frustrated", "irritated"],
    "positive": ["happy", "joy", "excited", "grateful", "relaxed", "hopeful"]
}

# --- Conversational + Empathetic Responses ---
responses = {
    "stress": [
        "💚 That sounds like a lot to carry. Sometimes when stress feels heavy, a few tiny things can help:\n"
        "👉 Try taking 3 deep breaths with your eyes closed.\n"
        "👉 Break your tasks into just *one small step* at a time.\n"
        "👉 Reward yourself with a stretch, tea, or music after completing something small.",

        "🌱 I can sense the weight in your words. You don’t have to solve everything right now. "
        "Maybe pause for a moment and:\n"
        "1️⃣ Write down only the *top 3 things* you need to handle today.\n"
        "2️⃣ Pick one to start with.\n"
        "3️⃣ Be kind to yourself for showing up at all."
    ],

    "sadness": [
        "💙 I’m sorry you’re feeling this way. Sometimes sadness just needs to be acknowledged. "
        "Maybe these could help even a little:\n"
        "👉 Put on a song that matches your mood and let yourself feel it.\n"
        "👉 Write out what’s on your mind without judging it.\n"
        "👉 Reach out to someone safe, even with a small message like *'thinking of you.'*", 

        "🌻 It sounds like your heart feels heavy. One thing that sometimes helps is grounding yourself:\n"
        "1️⃣ Look around and name 5 things you can see.\n"
        "2️⃣ Place your hand over your heart and notice your breathing.\n"
        "3️⃣ Whisper to yourself: *I’m allowed to feel this, and it will pass.*"
    ],

    "anger": [
        "❤️ I can tell you’re really upset. Anger is natural—it shows something important to you was hurt. "
        "To ease the fire a little:\n"
        "👉 Step back and breathe slowly, in for 4 counts, out for 6.\n"
        "👉 If you can, move—shake out your arms, take a walk.\n"
        "👉 Write your anger down, then crumple or rip the page as a release.",

        "🔥 That frustration sounds intense. Here’s something to try right now:\n"
        "1️⃣ Name what triggered you out loud.\n"
        "2️⃣ Exhale slowly as if you’re blowing the anger out.\n"
        "3️⃣ Do something physical—clap your hands, squeeze a pillow, or splash water on your face."
    ],

    "positive": [
        "🌸 I love hearing that! It’s important to let yourself enjoy these moments. "
        "Maybe:\n"
        "👉 Pause and smile, soaking it in.\n"
        "👉 Write one thing you’re grateful for right now.\n"
        "👉 Think of someone you can share this good energy with today 💚.",

        "🌞 That’s wonderful! Hold onto this brightness by:\n"
        "1️⃣ Snapping a quick photo, or writing one sentence about this moment.\n"
        "2️⃣ Taking a deep breath and letting the happiness sink in.\n"
        "3️⃣ Celebrating yourself in a small way—a treat, a stretch, a dance."
    ],

    "neutral": [
        "🌱 Thanks for sharing. Even if nothing feels big right now, little check-ins matter. "
        "You could:\n"
        "👉 Take one slow, intentional breath.\n"
        "👉 Notice how your body feels in this moment.\n"
        "👉 Write one word that matches your current state.",

        "💚 Sometimes we don’t know exactly what we feel—and that’s okay. Maybe:\n"
        "1️⃣ Place your hand on your chest.\n"
        "2️⃣ Notice your heartbeat or breathing.\n"
        "3️⃣ Just remind yourself: *I am safe in this moment.*"
    ],

    "urgent": [
        "🚨 I hear so much pain in what you shared. Please know this: you do **not** have to face it alone. "
        "If you are thinking about harming yourself:\n"
        "📞 In India, you can call **AASRA at +91-9820466726**.\n"
        "🌍 If outside India, please search for your local suicide prevention hotline.\n"
        "💚 If you’re in immediate danger, please dial your local emergency number right away."
    ],

    "closing": [
        "🌱 Thank you for opening up today. Even small steps toward self-care matter. You did well 💚.",

        "🌸 I’m glad we could share this moment together. Remember: feelings change, and brighter days come. "
        "Keep going—you’re stronger than you know.",

        "💚 Our chat is ending for now, but your journey continues. Carry kindness with you, and know that you matter deeply. 🌟"
    ]
}


# --- Analyze message ---
def analyze_message(message):
    message = message.lower()

    # Urgent keyword check
    urgent_words = ["suicide", "kill myself", "end my life", "self-harm", "die", "overdose"]
    if any(word in message for word in urgent_words):
        return "urgent", 0

    # Category detection
    detected_category = "neutral"
    for cat, keywords in categories.items():
        if any(word in message for word in keywords):
            detected_category = cat
            break

    # Sentiment analysis
    sentiment_score = TextBlob(message).sentiment.polarity

    return detected_category, sentiment_score


# --- Get conversational, human-like response ---
def get_response(category, sentiment_score):
    if category == "urgent":
        return responses["urgent"][0]

    if category == "closing":
        return random.choice(responses["closing"])

    # Sentiment-aware conversational reply
    if sentiment_score <= -0.3:  # very negative
        return random.choice(responses.get("sadness", []))
    elif sentiment_score >= 0.3:  # positive
        return random.choice(responses.get("positive", []))
    else:  # neutral or mild
        return random.choice(responses.get(category, responses["neutral"]))
