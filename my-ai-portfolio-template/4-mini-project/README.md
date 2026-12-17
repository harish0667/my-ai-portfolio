# Release Notes Generator from Commits

## Live Demo

**Try the application here:**

[Launch Release Notes Generator – Live Demo](https://harish0667-ai-portfolio.streamlit.app/)

## GitHub Repository

[View Source Code on GitHub](https://github.com/harish0667/my-ai-portfolio)

## Project Overview

The Release Notes Generator from Commits is an AI-powered application that automatically generates user-friendly release notes and technical changelogs from Git commit history.

It helps developers reduce manual documentation work and organize software updates.

## Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Generative AI

## Key Features

1. Upload Git commit history using a CSV file.
2. Validate uploaded commit data.
3. Filter commits based on release versions.
4. Classify commits into features, bug fixes and improvements.
5. Generate user-friendly release notes.
6. Generate technical changelogs.
7. Download generated documentation.

## Dataset

The project uses a CSV dataset containing:

- commit_hash
- author
- date
- message
- files_changed
- release_tag

## How to Run Locally

1. Clone the repository:

   `git clone https://github.com/harish0667/my-ai-portfolio.git`

2. Navigate to the project folder:

   `cd my-ai-portfolio/my-ai-portfolio-template/4-mini-project`

3. Install dependencies:

   `pip install -r requirements.txt`

4. Configure your Groq API key securely using Streamlit secrets or a local environment file.

5. Run the application:

   `streamlit run app.py`

## Project Output

The application generates:
- User-friendly release notes.
- Technical changelogs.

## Learning Outcomes

- Learned Python application development.
- Gained experience with Generative AI.
- Practiced CSV data processing using Pandas.
- Learned Streamlit application deployment.
- Understood AI-assisted documentation automation.

## Author

GitHub: [harish0667](https://github.com/harish0667)
