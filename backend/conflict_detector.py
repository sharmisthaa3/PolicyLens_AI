from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ConflictDetector:

    def __init__(self):
        # Similarity threshold
        self.threshold = 0.60

        # Words indicating negative meaning
        self.negative_words = [
            "not",
            "never",
            "must not",
            "shall not",
            "may not",
            "prohibited",
            "disable",
            "deny",
            "forbidden",
            "cannot"
        ]

    # -----------------------------------
    # Check if sentence contains negation
    # -----------------------------------
    def is_negative(self, sentence):

        sentence = sentence.lower()

        return any(word in sentence for word in self.negative_words)

    # -----------------------------------
    # Detect conflicts
    # -----------------------------------
    def detect(self, policies):

        conflicts = []

        if len(policies) < 2:
            return conflicts

        sentences = [item["sentence"] for item in policies]

        vectorizer = TfidfVectorizer(stop_words="english")

        tfidf = vectorizer.fit_transform(sentences)

        similarity_matrix = cosine_similarity(tfidf)

        total = len(sentences)

        for i in range(total):

            for j in range(i + 1, total):

                similarity = similarity_matrix[i][j]

                if similarity < self.threshold:
                    continue

                first_negative = self.is_negative(sentences[i])
                second_negative = self.is_negative(sentences[j])

                # Conflict only if meanings are opposite
                if first_negative != second_negative:

                    conflicts.append({

                        "policy1": policies[i]["policy"],

                        "policy2": policies[j]["policy"],

                        "sentence1": sentences[i],

                        "sentence2": sentences[j],

                        "reason": "Possible contradiction detected",

                        "confidence": round(float(similarity), 2)

                    })

        return conflicts


# ==========================================
# Public Function
# ==========================================

def detect_conflicts(parsed_policies):

    detector = ConflictDetector()

    return detector.detect(parsed_policies)