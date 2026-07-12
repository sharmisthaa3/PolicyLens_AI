import os
import re


# Words that indicate a policy rule
OBLIGATION_WORDS = [
    "must",
    "shall",
    "should",
    "required",
    "mandatory",
    "recommended",
    "prohibited",
    "must not",
    "shall not",
    "may not"
]


class PolicyParser:

    def __init__(self):
        pass

    # -------------------------
    # Read TXT / MD file
    # -------------------------

    def read_file(self, filepath):

        with open(filepath, "r", encoding="utf-8") as file:

            return file.read()

    # -------------------------
    # Split Sentences
    # -------------------------

    def split_sentences(self, text):

        sentences = re.split(r"[.!?\n]+", text)

        cleaned = []

        for sentence in sentences:

            sentence = sentence.strip()

            if len(sentence) > 5:

                cleaned.append(sentence)

        return cleaned

    # -------------------------
    # Detect Rule
    # -------------------------

    def is_rule(self, sentence):

        sentence = sentence.lower()

        for word in OBLIGATION_WORDS:

            if word in sentence:

                return True

        return False

    # -------------------------
    # Extract Subject
    # -------------------------

    def extract_subject(self, sentence):

        words = sentence.split()

        if len(words) == 0:

            return ""

        return words[0]

    # -------------------------
    # Extract Priority
    # -------------------------

    def extract_priority(self, sentence):

        sentence = sentence.lower()

        if "must not" in sentence:

            return "Prohibited"

        if "shall not" in sentence:

            return "Prohibited"

        if "must" in sentence:

            return "Mandatory"

        if "shall" in sentence:

            return "Mandatory"

        if "required" in sentence:

            return "Mandatory"

        if "should" in sentence:

            return "Recommended"

        if "recommended" in sentence:

            return "Recommended"

        return "Informational"

    # -------------------------
    # Parse One Policy
    # -------------------------

    def parse_policy(self, filepath):

        filename = os.path.basename(filepath)

        text = self.read_file(filepath)

        sentences = self.split_sentences(text)

        results = []

        for sentence in sentences:

            if self.is_rule(sentence):

                results.append({

                    "policy": filename,

                    "sentence": sentence,

                    "subject": self.extract_subject(sentence),

                    "action": sentence,

                    "priority": self.extract_priority(sentence)

                })

        return results


# =======================================
# Public Function
# =======================================

def parse_uploaded_policies(files):

    parser = PolicyParser()

    parsed = []

    for file in files:

        parsed.extend(parser.parse_policy(file))

    return parsed