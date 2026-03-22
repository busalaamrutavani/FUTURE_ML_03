import spacy  # type: ignore
from spacy.matcher import PhraseMatcher  # type: ignore

class SkillExtractor:
    # Skill map for normalization (common synonyms)
    SKILL_SYNONYMS = {
        "ai": ["artificial intelligence", "ai"],
        "ml": ["machine learning", "ml"],
        "nlp": ["natural language processing", "nlp"],
        "js": ["javascript", "js"],
        "node": ["nodejs", "node.js", "node"],
        "sql": ["postgres", "mysql", "sql server", "sql"]
    }

    def __init__(self, model="en_core_web_sm"):
        try:
            self.nlp = spacy.load(model)
        except OSError:
            print(f"Model {model} not found. Please run 'python -m spacy download {model}'")
            self.nlp = None
        
        self.matcher = PhraseMatcher(self.nlp.vocab) if self.nlp else None

    def extract_skills(self, text, skill_list):
        """
        Extracts skills from text based on a predefined skill list.
        Includes common variations and synonyms for robust matching.
        """
        text_lower = text.lower()
        extracted_skills = set()
        
        synonyms = self.SKILL_SYNONYMS

        # Expand search list with synonyms
        effective_skill_list = []
        for s in skill_list:
            norm_s = s.lower()
            effective_skill_list.append(s)
            
            # Use .get() to avoid potential IDE subscript confusion
            syns = synonyms.get(norm_s)
            if syns:
                for syn in syns:
                    if syn not in effective_skill_list:
                        effective_skill_list.append(syn)

        # Local anchors for type safety
        nlp_engine = self.nlp
        phrase_matcher = self.matcher

        if nlp_engine is not None and phrase_matcher is not None:
            # Prepare patterns
            patterns = [nlp_engine.make_doc(skill.lower()) for skill in effective_skill_list]
            phrase_matcher.add("SKILL", patterns)

            doc = nlp_engine(text_lower)
            matches = phrase_matcher(doc)
            
            for _, start, end in matches:
                span = doc[start:end]
                skill_found = span.text.lower()
                
                # Map found synonym back to original skill
                for original_skill in skill_list:
                    orig_lower = original_skill.lower()
                    if skill_found == orig_lower:
                        extracted_skills.add(original_skill)
                    else:
                        orig_syns = synonyms.get(orig_lower)
                        if orig_syns and skill_found in orig_syns:
                            extracted_skills.add(original_skill)
        else:
            # Fallback: Basic keyword matching
            import re
            for original_skill in skill_list:
                orig_lower = original_skill.lower()
                search_terms = [orig_lower]
                
                orig_syns = synonyms.get(orig_lower)
                if orig_syns:
                    search_terms.extend(orig_syns)
                
                for term in search_terms:
                    if re.search(rf'\b{re.escape(term)}\b', text_lower):
                        extracted_skills.add(original_skill)
                        break
        
        return list(extracted_skills)
        
        return list(extracted_skills)

if __name__ == "__main__":
    # Test skill extractor
    extractor = SkillExtractor()
    if extractor.nlp:
        text = "Experienced Python developer with expertise in Machine Learning, Scikit-learn, and NLP."
        skills_to_find = ["Python", "Machine Learning", "Scikit-learn", "NLP", "Java", "AWS"]
        found_skills = extractor.extract_skills(text, skills_to_find)
        print(f"Extracted Skills: {found_skills}")
