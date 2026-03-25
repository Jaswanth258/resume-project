from sentence_transformers import SentenceTransformer, util
import torch

class ResumeScorer:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)

    def get_similarity_score(self, job_description, resume_text):
        if not job_description or not resume_text:
            return 0.0
        
        # Compute embeddings
        embeddings1 = self.model.encode(job_description, convert_to_tensor=True)
        embeddings2 = self.model.encode(resume_text, convert_to_tensor=True)
        
        # Compute cosine similarity
        cosine_score = util.cos_sim(embeddings1, embeddings2)
        return cosine_score.item()

    def get_explanation(self, job_description, resume_text):
        """Identifies matching keywords and phrases to explain the similarity score."""
        import re
        
        # Simple keyword extraction (can be improved with NLP)
        def get_keywords(text):
            # Focus on capitalized words and common technical terms
            words = re.findall(r'\b[A-Za-z\#\+\.]{2,}\b', text)
            return set(w.lower() for w in words if len(w) > 2)

        jd_keywords = get_keywords(job_description)
        resume_keywords = get_keywords(resume_text)
        
        # Common technical terms often found in JD/Resumes
        tech_vocab = {"python", "java", "nlp", "bert", "sbert", "pytorch", "tensorflow", "api", "sql", "aws", "docker", "kubernetes", "agile", "scrum", "ml", "machine learning", "deep learning"}
        
        matches = jd_keywords.intersection(resume_keywords).intersection(tech_vocab)
        
        # Find top matching phrases (ngram-like overlap)
        explanation = {
            "matched_skills": list(matches),
            "match_count": len(matches),
            "recommendation": "High Match" if len(matches) > 3 else "Partial Match" if len(matches) > 0 else "Low Match"
        }
        return explanation
