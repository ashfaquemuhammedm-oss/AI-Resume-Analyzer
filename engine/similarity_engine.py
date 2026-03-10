from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SimilarityEngine:

    def calculateTFIDF(self, resumeText, jdText):

        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform([resumeText, jdText])

        similarity = cosine_similarity(vectors[0], vectors[1])

        return similarity[0][0]