import json
import os
from preprocessing import clean_text
from skill_extractor import SkillExtractor
from ranker import ResumeRanker

def load_data(resumes_path, jd_path):
    with open(resumes_path, 'r') as f:
        resumes = json.load(f)
    with open(jd_path, 'r') as f:
        job_description = json.load(f)
    return resumes, job_description

def main():
    # Paths
    base_path = "c:\\Users\\user\\OneDrive\\Desktop\\Amruta\\ml_03"
    data_path = os.path.join(base_path, "data")
    resumes_file = os.path.join(data_path, "resumes.json")
    jd_file = os.path.join(data_path, "job_description.json")

    print("--- Resume Screening & Ranking System ---")
    
    # 1. Load Data
    print("Loading resumes and job description...")
    resumes, jd = load_data(resumes_file, jd_file)
    
    # 2. Preprocess Text
    print("Preprocessing text...")
    jd_text = jd['description']
    jd_cleaned = clean_text(jd_text)
    
    resume_texts = [r['skills'] + " " + r['experience'] for r in resumes]
    resumes_cleaned = [clean_text(t) for t in resume_texts]
    
    # 3. Extract Skills
    print("Extracting skills...")
    extractor = SkillExtractor()
    required_skills = jd['required_skills']
    
    candidate_results = []
    for i, resume in enumerate(resumes):
        found_skills = extractor.extract_skills(resume_texts[i], required_skills)
        missing_skills = list(set(required_skills) - set(found_skills))
        
        candidate_results.append({
            "name": resume['name'],
            "found_skills": found_skills,
            "missing_skills": missing_skills
        })

    # 4. Rank Candidates
    print("Ranking candidates...")
    ranker = ResumeRanker()
    scores = ranker.rank_resumes(jd_cleaned, resumes_cleaned)
    
    for i, score in enumerate(scores):
        candidate_results[i]["score"] = score

    # 5. Sort and Display Results
    # Sort by score descending
    candidate_results.sort(key=lambda x: x['score'], reverse=True)

    print("\n--- Ranking Results ---")
    for i, result in enumerate(candidate_results):
        print(f"\n{i+1}. {result['name']}")
        print(f"   Score: {result['score']:.4f}")
        print(f"   Skills Found: {', '.join(result['found_skills']) if result['found_skills'] else 'None'}")
        print(f"   Missing Skills: {', '.join(result['missing_skills']) if result['missing_skills'] else 'None'}")

if __name__ == "__main__":
    main()
