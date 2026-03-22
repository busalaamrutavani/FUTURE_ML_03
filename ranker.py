from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

class ResumeRanker:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()

    def rank_resumes(self, job_description, resumes):
        """
        Ranks resumes based on cosine similarity to the job description.
        """
        # Combine JD and resumes into a list for vectorization
        texts = [job_description] + resumes
        
        # Fit and transform
        tfidf_matrix = self.vectorizer.fit_transform(texts)
        
        # Calculate cosine similarity between JD (index 0) and all resumes (index 1 onwards)
        similarities = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
        
        return similarities

if __name__ == "__main__":
    # Test ranker
    ranker = ResumeRanker()
    jd = "Python developer with machine learning experience"
    resumes = [
        "Experienced Python developer specializing in ML and data science",
        "Backend engineer with Java and Spring skills",
        "Data analyst with Python and SQL experience"
    ]
    scores = ranker.rank_resumes(jd, resumes)
    for i, score in enumerate(scores):
        print(f"Resume {i+1} Score: {score:.4f}")
