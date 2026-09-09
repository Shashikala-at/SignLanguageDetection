class SentenceBuilder:

    def __init__(self):
        self.words = []

    def add_word(self, word):
        if word == "No Sign":
            return

        # Avoid duplicate consecutive words
        if len(self.words) == 0 or self.words[-1] != word:
            self.words.append(word)

    def get_sentence(self):
        return " ".join(self.words)

    def clear(self):
        self.words = []