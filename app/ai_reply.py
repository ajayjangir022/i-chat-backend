def generate_ai_reply(text: str, emotion: str) -> str:
    if not text or len(text.strip()) == 0:
        return "Type something 🙂"

    # Simple AI reply logic (fast + stable)
    if emotion in ["happy", "surprise"]:
        return f"Nice! 😄 I can feel you're {emotion}. Tell me more!"
    if emotion in ["sad"]:
        return "Ohh 🥺 don't worry, I'm here with you."
    if emotion in ["angry"]:
        return "Calm down bro 😅 let's solve it together."
    if emotion in ["fear"]:
        return "No stress 😌 you're safe. Let's go step by step."
    return "Okay ✅ got it!"