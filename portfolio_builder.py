import anthropic
import os
from dotenv import load_dotenv
from typing import List, Dict

load_dotenv()


class PortfolioBuilder:
    def __init__(self, api_key: str = None):
        """
        Initialize the Portfolio Builder
        
        Args:
            api_key: Anthropic API key. If None, will try to get from environment.
        """
        if api_key is None:
            api_key = os.environ.get("ANTHROPIC_API_KEY")
        
        if not api_key:
            raise ValueError("API key is required. Set ANTHROPIC_API_KEY environment variable or pass it directly.")
        
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = "claude-sonnet-4-20250514"
    
    def generate_portfolio_structure(self, background: str, projects: List[str]) -> str:
        """
        Generate portfolio website structure
        
        Args:
            background: Professional background/experience
            projects: List of project names
            
        Returns:
            Portfolio structure and design recommendations
        """
        prompt = f"""Design a portfolio website structure for an AI PM:
Background: {background}
Projects Completed:
{chr(10).join(f"- {project}" for project in projects)}
Create:
1. **Site Structure**:
   - Homepage
   - About
   - Projects (showcase)
   - Writing
   - Contact
2. **Homepage Design**:
   - Hero section (headline + value prop)
   - Featured projects (3-4 highlights)
   - Latest articles
   - Call to action
3. **Project Pages**:
   - What to include for each project
   - How to structure case studies
   - Visuals/demos needed
4. **About Page**:
   - Professional story
   - Expertise areas
   - Career highlights
   - Personal touch
5. **Tech Stack Recommendation**:
   - Static site generator or framework
   - Hosting platform
   - Analytics
Make it professional but distinctive."""
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2500,
            system="You are a UX designer and career coach specializing in technical portfolios.",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def write_project_case_study(self, project: Dict) -> str:
        """
        Write a compelling project case study
        
        Args:
            project: Dictionary with 'name', 'description', 'tech', 'impact'
            
        Returns:
            Case study content
        """
        prompt = f"""Write a case study for this project:
Project: {project['name']}
Description: {project['description']}
Tech Stack: {', '.join(project['tech'])}
Impact: {project['impact']}
Structure:
1. **Overview** (2-3 sentences):
   - What is it?
   - Why did you build it?
2. **Challenge**:
   - Problem you solved
   - Constraints you faced
3. **Approach**:
   - How you solved it
   - Key technical decisions
   - Why those choices?
4. **Implementation** (technical details):
   - Architecture
   - Key technologies
   - Code highlights
5. **Results**:
   - What you learned
   - Impact created
   - Future improvements
6. **Demo**:
   - Link to live demo/GitHub
   - Screenshots/video
Write in first person, show your thinking process."""
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            system="You are a technical writer specializing in project case studies. Make technical work accessible and compelling.",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def create_about_section(self, career_highlights: List[str], expertise: List[str], personal: str) -> str:
        """
        Write compelling about section
        
        Args:
            career_highlights: List of career achievements
            expertise: List of expertise areas
            personal: Personal note/bio
            
        Returns:
            About section content
        """
        prompt = f"""Write an "About" section for an AI PM portfolio:
Career Highlights:
{chr(10).join(f"- {highlight}" for highlight in career_highlights)}
Expertise:
{chr(10).join(f"- {exp}" for exp in expertise)}
Personal Note: {personal}
Requirements:
- Professional but personable
- Tell a story (not just list accomplishments)
- Show passion for AI/product
- Include call to action
- 200-300 words
Write in first person, conversational tone."""
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1000,
            system="You are a career storyteller. Help people present their best professional selves authentically.",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def generate_homepage_content(self, name: str, tagline: str, featured_projects: List[str]) -> str:
        """
        Generate homepage hero section and content
        
        Args:
            name: Your name
            tagline: Professional tagline
            featured_projects: List of featured project names
            
        Returns:
            Homepage content
        """
        prompt = f"""Create homepage content for a portfolio:
Name: {name}
Tagline: {tagline}
Featured Projects:
{chr(10).join(f"- {project}" for project in featured_projects)}
Include:
1. **Hero Section**: Compelling headline and subheadline
2. **Value Proposition**: What makes this person unique
3. **Featured Projects Intro**: Brief intro to project showcase
4. **Call to Action**: Clear next steps for visitors
Make it engaging and professional."""
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1500,
            system="You are a copywriter specializing in professional portfolios. Create compelling, conversion-focused content.",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text


# Example usage
if __name__ == "__main__":
    import sys
    
    try:
        builder = PortfolioBuilder()
        
        # Example projects
        projects = [
            {
                "name": "AI Meeting Summarizer",
                "description": "Claude-powered tool that generates structured meeting summaries with action items",
                "tech": ["Python", "Claude API", "Streamlit"],
                "impact": "Saves team 5 hours/week on meeting documentation"
            },
            {
                "name": "Multi-Agent Research System",
                "description": "Agentic AI system that researches competitors and generates strategic reports",
                "tech": ["Python", "Claude API", "Tool Use"],
                "impact": "Reduced competitive analysis time from 8 hours to 30 minutes"
            }
        ]
        
        portfolio_structure = builder.generate_portfolio_structure(
            background="Head of Product at Amazon, launched GenAI products for 60M+ customers",
            projects=[p['name'] for p in projects]
        )
        
        print("="*60)
        print("PORTFOLIO STRUCTURE")
        print("="*60)
        print(portfolio_structure)
        
    except ValueError as e:
        print(f"Error: {e}")
        print("\nSet your API key:")
        print("export ANTHROPIC_API_KEY='your-key'")
        print("\nOr create a .env file with:")
        print("ANTHROPIC_API_KEY=your-key")

