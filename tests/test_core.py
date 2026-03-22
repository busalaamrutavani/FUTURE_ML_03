import unittest
from preprocessing import clean_text
from skill_extractor import SkillExtractor
from ranker import ResumeRanker

class TestResumeSystem(unittest.TestCase):
    def test_clean_text(self):
        text = "Python developer with 5+ years of experience!"
        cleaned = clean_text(text)
        self.assertEqual(cleaned, "python developer years experience")

    def test_skill_extraction(self):
        extractor = SkillExtractor()
        text = "I am a Python and Machine Learning expert."
        skills = ["Python", "Java", "Machine Learning"]
        found = extractor.extract_skills(text, skills)
        self.assertIn("Python", found)
        self.assertIn("Machine Learning", found)
        self.assertNotIn("Java", found)

    def test_ranker(self):
        ranker = ResumeRanker()
        jd = "python developer"
        resumes = ["python developer", "java engineer"]
        scores = ranker.rank_resumes(jd, resumes)
        self.assertEqual(len(scores), 2)
        self.assertGreater(scores[0], scores[1])

if __name__ == "__main__":
    unittest.main()
