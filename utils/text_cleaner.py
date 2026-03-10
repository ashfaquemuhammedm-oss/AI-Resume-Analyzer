import re

class TextCleaner:

    def clean(self, text):

        text = text.lower()

        text = re.sub(r'[^a-zA-Z ]', ' ', text)

        return text