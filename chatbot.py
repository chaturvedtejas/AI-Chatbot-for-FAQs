"""FAQ matching: finds the known question that shares the most important words with the user's question."""
import json
import math
import re
from collections import Counter
from pathlib import Path

FAQ_FILE = Path(__file__).with_name("faqs.json")
THRESHOLD = 0.6  # 1.0 means the same words, 0 means nothing in common
FILLER = {"please", "tell", "me", "hey", "hi", "hello", "can", "could", "a", "the"}
UNKNOWN = "Sorry, I don't know the answer to that."


def words(text):
    text = re.sub(r"\b(what|who|how)['’]?s\b", r"\1 is", text.lower())
    text = re.sub(r"\b(this|the) (chat)?bot\b", "you", text)
    found = re.findall(r"\w+", text)
    return [word for word in found if word not in FILLER] or found


class FaqBot:
    def __init__(self, faqs):
        self.entries = [(Counter(words(q)), faq["answer"]) for faq in faqs for q in faq["questions"]]
        seen_in = Counter(word for entry, _ in self.entries for word in entry)
        # Words found in many questions ("what", "you") count less than rare ones ("name").
        self.weight = {word: 1 + math.log(len(self.entries) / n) for word, n in seen_in.items()}
        # A word no FAQ contains is a strong sign that the question is about something else.
        self.unseen = 2 * (1 + math.log(len(self.entries)))

    def _vector(self, counts):
        return {word: n * self.weight.get(word, self.unseen) for word, n in counts.items()}

    def score(self, a, b):
        """Cosine similarity of two weighted word lists."""
        a, b = self._vector(a), self._vector(b)
        size = math.hypot(*a.values()) * math.hypot(*b.values())
        return sum(value * b.get(word, 0) for word, value in a.items()) / size if size else 0.0

    def answer(self, question):
        asked = Counter(words(question))
        score, reply = max(((self.score(asked, known), text) for known, text in self.entries), key=lambda x: x[0])
        return reply if score >= THRESHOLD else UNKNOWN


def load_bot(path=FAQ_FILE):
    return FaqBot(json.loads(Path(path).read_text(encoding="utf-8")))


def main():
    bot = load_bot()
    print("Welcome to the AI FAQ Chatbot! Type 'exit' to quit.")
    while (question := input("You: ").strip()).lower() != "exit":
        print("Bot:", bot.answer(question))
    print("Bot: Goodbye!")


if __name__ == "__main__":
    main()
