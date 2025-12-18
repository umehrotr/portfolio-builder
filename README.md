# Portfolio Builder

An AI-powered tool to help AI Product Managers build professional portfolio websites. Generate site structures, case studies, about sections, and homepage content with Claude AI.

## Features

- 🏗️ **Site Structure Generator**: Complete website architecture and design recommendations
- 📝 **Case Study Writer**: Compelling project narratives with technical details
- 👤 **About Section Creator**: Professional bios that tell your story
- 🏠 **Homepage Generator**: Hero sections and engaging homepage content
- 🎨 **Streamlit UI**: Beautiful, interactive web interface

## Installation

1. Clone the repository:
```bash
git clone https://github.com/umehrotr/portfolio-builder.git
cd portfolio-builder
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Anthropic API key:
```bash
export ANTHROPIC_API_KEY="your-api-key"
```

Or create a `.env` file:
```
ANTHROPIC_API_KEY=your-api-key
```

## Usage

### Streamlit App (Recommended)

Run the interactive web app:

```bash
streamlit run app.py
```

The app provides four main features:
1. **Site Structure**: Generate complete portfolio website architecture
2. **Case Studies**: Write compelling project case studies
3. **About Section**: Create professional about/bio content
4. **Homepage**: Generate hero sections and homepage content

### Python Library

Use the `PortfolioBuilder` class programmatically:

```python
from portfolio_builder import PortfolioBuilder

builder = PortfolioBuilder()

# Generate site structure
structure = builder.generate_portfolio_structure(
    background="Head of Product at Amazon, launched GenAI products",
    projects=["AI Meeting Summarizer", "Multi-Agent System"]
)

# Write case study
case_study = builder.write_project_case_study({
    "name": "AI Meeting Summarizer",
    "description": "Claude-powered meeting summaries",
    "tech": ["Python", "Claude API", "Streamlit"],
    "impact": "Saves 5 hours/week"
})

# Create about section
about = builder.create_about_section(
    career_highlights=["Led product launch", "Built AI team"],
    expertise=["AI PM", "LLM Integration"],
    personal="Passionate about AI products"
)
```

## Deployment

### Streamlit Cloud

1. Push your code to GitHub
2. Go to [streamlit.io](https://streamlit.io/cloud)
3. Connect your GitHub repo
4. Add `ANTHROPIC_API_KEY` in Streamlit secrets
5. Deploy!

### Vercel (Static Site)

For a static portfolio site generated from the outputs:

1. Use the generated content to build a static site (Next.js, React, etc.)
2. Deploy to Vercel:
```bash
npm install -g vercel
vercel
```

## Use Cases

- **AI Product Managers**: Showcase your AI/ML projects
- **Technical Product Leaders**: Build professional portfolios
- **Career Transitions**: Create portfolios for new roles
- **Side Projects**: Document and showcase your work

## License

MIT

## Author

Built with ❤️ using Claude AI & Streamlit

