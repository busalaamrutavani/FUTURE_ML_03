import streamlit as st  # type: ignore
import json
import pandas as pd  # type: ignore
import plotly.express as px  # type: ignore
import os
from preprocessing import clean_text  # type: ignore
from skill_extractor import SkillExtractor  # type: ignore
from ranker import ResumeRanker  # type: ignore
from utils import extract_text_from_pdf  # type: ignore

# Page Config
st.set_page_config(page_title="AI Resume Screener Pro", layout="wide", initial_sidebar_state="expanded")

# Custom CSS for Premium Look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
    }
    
    .stMetric {
        background: rgba(255, 255, 255, 0.6);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        padding: 24px;
        border-radius: 16px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.07);
        border: 1px solid rgba(255, 255, 255, 0.18);
        transition: transform 0.3s ease;
    }
    
    .stMetric:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.1);
    }
    
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    }
    
    .skill-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin: 2px;
    }
    
    .skill-found {
        background-color: #d1fae5;
        color: #065f46;
        border: 1px solid #a7f3d0;
    }
    
    .skill-missing {
        background-color: #fee2e2;
        color: #991b1b;
        border: 1px solid #fecaca;
    }
    
    .sidebar .sidebar-content {
        background-color: #1a202c;
        color: white;
    }
    
    h1, h2, h3 {
        color: #2d3748;
    }
    
    .stButton>button {
        background: linear-gradient(90deg, #4F46E5 0%, #7C3AED 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.title("🎯 AI Resume Screener Pro")
    st.markdown("---")

    extractor = SkillExtractor()
    ranker = ResumeRanker()

    # Sidebar for Setup
    with st.sidebar:
        st.image("https://img.icons8.com/illustrations/external-flaticons-lineal-color-flat-icons/100/external-hiring-human-resources-flaticons-lineal-color-flat-icons-2.png", width=100)
        st.title("Configuration")
        use_sample = st.checkbox("🔥 Use Demo Data", value=True)
        st.divider()
        st.info("Upload resumes to see the AI agent in action. It extracts skills and ranks candidates based on semantic similarity.")

    col1, col2 = st.columns([1, 1], gap="large")

    jd_data = None
    resumes_data = []

    with col1:
        st.subheader("📋 Target Job Description")
        if use_sample:
            jd_path = os.path.join("data", "job_description.json")
            if os.path.exists(jd_path):
                with open(jd_path, 'r') as f:
                    jd_data = json.load(f)
                st.success(f"Matched: **{jd_data['title']}**")
                st.text_area("Description Preview", jd_data['description'], height=200, disabled=True)
            else:
                st.error("Sample JD not found.")
        else:
            jd_file = st.file_uploader("Upload JD (JSON)", type=['json'])
            if jd_file:
                jd_data = json.load(jd_file)
                st.success(f"Loaded: **{jd_data.get('title', 'Unknown')}**")
                st.text_area("Description Preview", jd_data.get('description', ''), height=200)

    with col2:
        st.subheader("📄 Candidate Pipeline")
        
        # New: Tabbed interface for Demo vs Uploads
        upload_tab, demo_tab = st.tabs(["📤 Upload Resumes", "💡 Demo Profiles"])
        
        with upload_tab:
            uploaded_files = st.file_uploader("Upload Resumes (PDF or JSON)", type=['json', 'pdf'], accept_multiple_files=True)
            for uploaded_file in uploaded_files:
                if uploaded_file.type == "application/json":
                    data = json.load(uploaded_file)
                    if isinstance(data, list):
                        for item in data:
                            item['source'] = 'Uploaded'
                        resumes_data.extend(data)
                    else:
                        data['source'] = 'Uploaded'
                        resumes_data.append(data)
                elif uploaded_file.type == "application/pdf":
                    text = extract_text_from_pdf(uploaded_file)
                    resumes_data.append({
                        "name": f"Candidate: {uploaded_file.name}",
                        "skills": "",
                        "experience": text,
                        "source": 'Uploaded'
                    })
            if resumes_data:
                uploaded_count = sum(1 for r in resumes_data if r.get('source') == 'Uploaded')
                if uploaded_count > 0:
                    st.success(f"Ready to analyze **{uploaded_count}** uploaded files!")
        
        with demo_tab:
            if use_sample:
                resumes_path = os.path.join("data", "resumes.json")
                if os.path.exists(resumes_path):
                    with open(resumes_path, 'r') as f:
                        demo_resumes = json.load(f)
                    for r in demo_resumes:
                        r['source'] = 'Demo'
                    resumes_data.extend(demo_resumes)
                    st.info(f"Loaded **{len(demo_resumes)}** sample profiles.")
                else:
                    st.error("Sample resumes not found.")
            else:
                st.write("*Demo profiles are currently disabled in settings.*")

    if jd_data and resumes_data:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("✨ Run AI Screening Engine"):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Combine logic
            required_skills = jd_data.get('required_skills', [])
            jd_cleaned = clean_text(jd_data.get('description', ''))
            
            candidate_results = []
            processed_resumes_text = []

            for res in resumes_data:
                full_text = f"{res.get('skills', '')} {res.get('experience', '')}"
                cleaned_text = clean_text(full_text)
                processed_resumes_text.append(cleaned_text)
                
                found_skills = extractor.extract_skills(full_text, required_skills)
                missing_skills = list(set(required_skills) - set(found_skills))
                
                candidate_results.append({
                    "Name": res.get('name', 'N/A'),
                    "Source": res.get('source', 'Unknown'),
                    "Found Skills": found_skills,
                    "Missing Skills": missing_skills,
                    "skill_count": len(found_skills)
                })

            # Simulate processing for UX
            for i in range(1, 101, 2):
                progress_bar.progress(i)
                status_text.text(f"Analyzing {len(candidate_results)} candidates... {i}%")
                import time; time.sleep(0.01)

            scores = ranker.rank_resumes(jd_cleaned, processed_resumes_text)
            for i, score in enumerate(scores):
                candidate_results[i]["MatchScore"] = round(score * 100, 1)

            df = pd.DataFrame(candidate_results).sort_values(by="MatchScore", ascending=False)

            st.balloons()
            st.header("📊 Screening Intel")
            
            # Key Insights Row
            m1, m2, m3 = st.columns(3)
            with m1:
                st.metric("Top Talent", df.iloc[0]['Name'])
            with m2:
                st.metric("Max Match", f"{df['MatchScore'].max()}%")
            with m3:
                st.metric("Analyzed", len(df))

            # Table and Charts
            tab1, tab2 = st.tabs(["📋 Leaderboard", "📈 Visual Analytics"])
            
            with tab1:
                st.dataframe(df[["Name", "Source", "MatchScore", "Found Skills", "Missing Skills"]], use_container_width=True)

            with tab2:
                c1, c2 = st.columns(2)
                with c1:
                    fig = px.bar(df, x="MatchScore", y="Name", orientation='h', 
                                title="Similarity Benchmarks", color="MatchScore",
                                color_continuous_scale="Viridis")
                    fig.update_layout(showlegend=False)
                    st.plotly_chart(fig, use_container_width=True)
                with c2:
                    fig2 = px.scatter(df, x="skill_count", y="MatchScore", text="Name",
                                    size="skill_count", color="MatchScore",
                                    title="Skill Count vs. Semantic Match")
                    st.plotly_chart(fig2, use_container_width=True)

            # Deep Dive
            st.divider()
            st.subheader("🔍 Individual Profile Breakdown")
            for _, row in df.iterrows():
                with st.expander(f"Analysis for {row['Name']} - {row['MatchScore']}% Match"):
                    sc1, sc2 = st.columns(2)
                    with sc1:
                        st.write("**✅ Validated Skills**")
                        if row['Found Skills']:
                            html_skills = "".join([f'<span class="skill-badge skill-found">{s}</span>' for s in row['Found Skills']])
                            st.markdown(html_skills, unsafe_allow_html=True)
                        else: st.write("*No exact matches found.*")
                    with sc2:
                        st.write("**⚠️ Missing Priority Skills**")
                        if row['Missing Skills']:
                            html_missing = "".join([f'<span class="skill-badge skill-missing">{s}</span>' for s in row['Missing Skills']])
                            st.markdown(html_missing, unsafe_allow_html=True)
                        else: st.write("*All required skills present!*")

if __name__ == "__main__":
    main()
