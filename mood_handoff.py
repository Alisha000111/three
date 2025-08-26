import random
class MoodAnalyzer:
    def __init__(self):
        self.moods = ['happy', 'sad', 'angry', 'stressed', 'excited', 'neutral', 'anxious']
        self.activities = {
            'sad': [
                "Listen to your favorite music",
                "Watch a funny movie or show",
                "Call a friend or family member",
                "Take a walk in nature"
            ],
            'stressed': [
                "Do 5 minutes of deep breathing",
                "Take a short walk outside",
                "Drink a cup of herbal tea",
                "Write down your thoughts in a journal"
            ],
            'anxious': [
                "Practice mindfulness meditation",
                "Do some light stretching",
                "Listen to calming sounds",
                "Focus on your breathing for 2 minutes"
            ]
        }
    def analyze_mood(self, message):
        """Agent 1: Analyze user's mood bina API ke"""
        print("🤖 Agent 1 is analyzing your mood (without API)...")
        message_lower = message.lower()
        if any(word in message_lower for word in ['happy', 'joy', 'excited', 'good', 'great']):
            return 'happy'
        elif any(word in message_lower for word in ['sad', 'unhappy', 'depressed', 'upset']):
            return 'sad'
        elif any(word in message_lower for word in ['angry', 'mad', 'frustrated', 'annoyed']):
            return 'angry'
        elif any(word in message_lower for word in ['stressed', 'pressure', 'tension', 'busy']):
            return 'stressed'
        elif any(word in message_lower for word in ['anxious', 'nervous', 'worried', 'scared']):
            return 'anxious'
        elif any(word in message_lower for word in ['excited', 'thrilled', 'eager']):
            return 'excited'
        else:
            return 'neutral'
    def suggest_activity(self, mood):
        """Agent 2: Suggest activity based on mood bina API ke"""
        if mood in self.activities:
            return random.choice(self.activities[mood])
        return None
def main():
    analyzer = MoodAnalyzer()
    user_message = input("How are you feeling today? ")
    mood = analyzer.analyze_mood(user_message)
    print(f"Detected mood: {mood}")
    if mood in ['sad', 'stressed', 'anxious']:
        print("\n🤖 Agent 2 is suggesting an activity...")
        suggestion = analyzer.suggest_activity(mood)
        print(f"💡 Suggestion: {suggestion}")
    else:
        print("\n🌟 Great! Keep up the positive mood!")
if __name__ == "__main__":
    main()