from collections import deque, Counter

class EmotionBuffer:
    def __init__(self, size=5):
        self.buffer = deque(maxlen=size)

    def add(self, emotion: str) -> str:
        if not emotion:
            return "neutral"

        self.buffer.append(emotion)
        return Counter(self.buffer).most_common(1)[0][0]