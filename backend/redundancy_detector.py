from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class RedundancyDetector:

    def __init__(self):

        self.threshold = 0.85

    # ---------------------------------------
    # Detect Duplicate Policies
    # ---------------------------------------

    def detect(self, policies):

        duplicates = []

        if len(policies) < 2:
            return duplicates

        sentences = [item["sentence"] for item in policies]

        vectorizer = TfidfVectorizer(stop_words="english")

        tfidf = vectorizer.fit_transform(sentences)

        similarity_matrix = cosine_similarity(tfidf)

        total = len(sentences)

        for i in range(total):

            for j in range(i + 1, total):

                similarity = similarity_matrix[i][j]

                if similarity >= self.threshold:

                    duplicates.append({

                        "policy1": policies[i]["policy"],

                        "policy2": policies[j]["policy"],

                        "sentence1": sentences[i],

                        "sentence2": sentences[j],

                        "score": f"{round(similarity*100,1)}%"

                    })

        return duplicates


# ============================================
# Public Function
# ============================================

def detect_duplicates(parsed_policies):

    detector = RedundancyDetector()

    return detector.detect(parsed_policies)