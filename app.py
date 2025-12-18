import streamlit as st
import anthropic
import os
from dotenv import load_dotenv
from typing import List, Dict
import json
from datetime import datetime

load_dotenv()

# Try Streamlit secrets first (for cloud), fall back to .env (for local)
try:
    api_key = st.secrets["ANTHROPIC_API_KEY"]
except:
    api_key = os.environ.get("ANTHROPIC_API_KEY")

st.set_page_config(
    page_title="Portfolio Builder",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
    }
    .section-header {
        color: #667eea;
        border-bottom: 2px solid #667eea;
        padding-bottom: 0.5rem;
        margin-bottom: 1.5rem;
    }
    .output-card {
        background: linear-gradient(145deg, #f8f9fa, #e9ecef);
        border-left: 4px solid #667eea;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Import the portfolio builder class
from portfolio_builder import PortfolioBuilder

# Header
st.markdown("""
<div class="main-header">
    <h1>🎨 Portfolio Builder</h1>
    <p style="font-size: 1.1rem; margin-top: 0.5rem;">AI-powered portfolio website generator for AI Product Managers</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ About")
    st.markdown("""
    Build a professional portfolio website with AI assistance:
    
    - 🏗️ **Site Structure**: Complete website architecture
    - 📝 **Case Studies**: Compelling project narratives
    - 👤 **About Section**: Professional bio and story
    - 🏠 **Homepage**: Hero sections and content
    
    **Perfect for:**
    - AI Product Managers
    - Technical Product Leaders
    - AI Engineers
    - Product Designers
    """)
    
    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.markdown("""
    - Be specific about your background
    - Include concrete project impacts
    - Highlight unique expertise
    - Show personality in personal notes
    """)

# Main content
if not api_key:
    st.error("⚠️ API key not found. Please set ANTHROPIC_API_KEY in your environment or Streamlit secrets.")
    st.info("For local development, create a `.env` file with: `ANTHROPIC_API_KEY=your-key`")
else:
    # Create tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "🏗️ Site Structure",
        "📝 Case Studies",
        "👤 About Section",
        "🏠 Homepage"
    ])
    
    builder = PortfolioBuilder(api_key)
    
    # Tab 1: Portfolio Structure
    with tab1:
        st.markdown('<h2 class="section-header">Generate Portfolio Structure</h2>', unsafe_allow_html=True)
        st.markdown("Get a complete website structure and design recommendations for your portfolio.")
        
        background = st.text_area(
            "Professional Background",
            placeholder="e.g., Head of Product at Amazon, launched GenAI products for 60M+ customers. 10+ years in AI product management...",
            height=100,
            help="Describe your professional experience and background",
            key="background_structure"
        )
        
        st.markdown("### Projects")
        st.markdown("Add your completed projects (one per line):")
        projects_input = st.text_area(
            "Project Names",
            placeholder="AI Meeting Summarizer\nMulti-Agent Research System\nCompetitive Analysis Tool\n...",
            height=150,
            help="List one project per line",
            key="projects_structure"
        )
        
        if st.button("🏗️ Generate Structure", type="primary", use_container_width=True, key="btn_structure"):
            if not background.strip() or not projects_input.strip():
                st.warning("⚠️ Please fill in both background and projects.")
            else:
                projects = [p.strip() for p in projects_input.split('\n') if p.strip()]
                
                with st.spinner("🔮 Generating portfolio structure..."):
                    try:
                        structure = builder.generate_portfolio_structure(
                            background=background,
                            projects=projects
                        )
                        
                        st.success("✅ Structure generated!")
                        st.markdown("---")
                        st.markdown(f'<div class="output-card">{structure}</div>', unsafe_allow_html=True)
                        
                        st.download_button(
                            "📥 Download Structure",
                            structure,
                            file_name=f"portfolio_structure_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    # Tab 2: Case Studies
    with tab2:
        st.markdown('<h2 class="section-header">Write Project Case Study</h2>', unsafe_allow_html=True)
        st.markdown("Create compelling case studies for your projects.")
        
        col1, col2 = st.columns(2)
        
        with col1:
            project_name = st.text_input("Project Name", key="case_name")
            project_description = st.text_area(
                "Description",
                placeholder="What does this project do? What problem does it solve?",
                height=100,
                key="case_description"
            )
        
        with col2:
            tech_stack = st.text_input(
                "Tech Stack (comma-separated)",
                placeholder="Python, Claude API, Streamlit, React",
                key="case_tech"
            )
            impact = st.text_area(
                "Impact",
                placeholder="What was the result? Quantify if possible.",
                height=100,
                key="case_impact"
            )
        
        if st.button("📝 Generate Case Study", type="primary", use_container_width=True, key="btn_case"):
            if not all([project_name, project_description, tech_stack, impact]):
                st.warning("⚠️ Please fill in all fields.")
            else:
                project = {
                    "name": project_name,
                    "description": project_description,
                    "tech": [t.strip() for t in tech_stack.split(',')],
                    "impact": impact
                }
                
                with st.spinner("🔮 Writing case study..."):
                    try:
                        case_study = builder.write_project_case_study(project)
                        
                        st.success("✅ Case study generated!")
                        st.markdown("---")
                        st.markdown(f'<div class="output-card">{case_study}</div>', unsafe_allow_html=True)
                        
                        st.download_button(
                            "📥 Download Case Study",
                            case_study,
                            file_name=f"case_study_{project_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    # Tab 3: About Section
    with tab3:
        st.markdown('<h2 class="section-header">Create About Section</h2>', unsafe_allow_html=True)
        st.markdown("Write a compelling about section for your portfolio.")
        
        st.markdown("### Career Highlights")
        highlights_input = st.text_area(
            "Career Highlights (one per line)",
            placeholder="Led product launch reaching 60M+ customers\nBuilt AI-first product team of 15\nShipped 10+ ML features in production\n...",
            height=120,
            key="highlights"
        )
        
        st.markdown("### Expertise")
        expertise_input = st.text_area(
            "Areas of Expertise (one per line)",
            placeholder="AI Product Management\nLLM Integration\nMultilingual AI Systems\nStakeholder Management\n...",
            height=100,
            key="expertise"
        )
        
        personal_note = st.text_area(
            "Personal Note",
            placeholder="What drives you? What's your passion? What makes you unique?",
            height=100,
            key="personal"
        )
        
        if st.button("👤 Generate About Section", type="primary", use_container_width=True, key="btn_about"):
            if not highlights_input.strip() or not expertise_input.strip() or not personal_note.strip():
                st.warning("⚠️ Please fill in all fields.")
            else:
                highlights = [h.strip() for h in highlights_input.split('\n') if h.strip()]
                expertise = [e.strip() for e in expertise_input.split('\n') if e.strip()]
                
                with st.spinner("🔮 Writing about section..."):
                    try:
                        about = builder.create_about_section(
                            career_highlights=highlights,
                            expertise=expertise,
                            personal=personal_note
                        )
                        
                        st.success("✅ About section generated!")
                        st.markdown("---")
                        st.markdown(f'<div class="output-card">{about}</div>', unsafe_allow_html=True)
                        
                        st.download_button(
                            "📥 Download About Section",
                            about,
                            file_name=f"about_section_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    # Tab 4: Homepage
    with tab4:
        st.markdown('<h2 class="section-header">Generate Homepage Content</h2>', unsafe_allow_html=True)
        st.markdown("Create compelling homepage hero section and content.")
        
        name = st.text_input("Your Name", key="homepage_name")
        tagline = st.text_input(
            "Professional Tagline",
            placeholder="e.g., AI Product Manager | Building the future of intelligent products",
            key="homepage_tagline"
        )
        
        featured_projects_input = st.text_area(
            "Featured Projects (one per line)",
            placeholder="AI Meeting Summarizer\nMulti-Agent Research System\n...",
            height=100,
            key="homepage_projects"
        )
        
        if st.button("🏠 Generate Homepage", type="primary", use_container_width=True, key="btn_homepage"):
            if not all([name, tagline, featured_projects_input]):
                st.warning("⚠️ Please fill in all fields.")
            else:
                featured_projects = [p.strip() for p in featured_projects_input.split('\n') if p.strip()]
                
                with st.spinner("🔮 Generating homepage content..."):
                    try:
                        homepage = builder.generate_homepage_content(
                            name=name,
                            tagline=tagline,
                            featured_projects=featured_projects
                        )
                        
                        st.success("✅ Homepage content generated!")
                        st.markdown("---")
                        st.markdown(f'<div class="output-card">{homepage}</div>', unsafe_allow_html=True)
                        
                        st.download_button(
                            "📥 Download Homepage",
                            homepage,
                            file_name=f"homepage_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem 0;">
    <p>Built with ❤️ using Claude AI & Streamlit</p>
    <p style="font-size: 0.9rem;">Portfolio Builder for AI Product Managers</p>
</div>
""", unsafe_allow_html=True)

