# ContentForge: Prompt-Powered Content Generator

## Project Description
ContentForge is an AI-powered terminal application that generates
Instagram captions using Python and the Groq LLM API.

This project is developed as part of Week 1 of the SkillMe
Generative AI Internship.

## Features
- Generates 3 Instagram captions for a given topic.
- Supports three tones: Funny, Professional and Casual.
- Generates captions with emojis and hashtags.
- Handles API and network errors.
- Validates empty topic input.
- Supports continuous caption generation.
- Type "quit" to exit the application.
- Uses a .env file to store the API key securely.

## Technologies Used
- Python
- Groq API
- GPT-OSS-20B
- python-dotenv

## Project Structure
ContentForge/
- main.py
- requirements.txt
- README.md
- .gitignore
- .env (local only, not uploaded to GitHub)

## Installation

### 1. Clone the Repository
Download or clone the project from GitHub.

### 2. Install Dependencies
Run the following command in the terminal:

    py -m pip install -r requirements.txt

### 3. Get a Groq API Key
- Visit https://console.groq.com/
- Create an account.
- Generate an API key.

### 4. Configure Environment Variables
Create a .env file in the project folder.

Add your API key:

    GROQ_API_KEY=your_api_key

### 5. Run the Application

    py main.py

## Sample Input
Topic: Python
Tone: Funny

## Sample Output
The application generates three creative Instagram captions
with relevant emojis and hashtags.

## Error Handling
The application displays a friendly message when an API
request fails or the internet connection is unavailable.

## Security
- Never share your API key publicly.
- Never upload the .env file to GitHub.
- The .gitignore file excludes sensitive environment files.

## Learning Outcomes
- Learned how to make LLM API calls using Python.
- Learned secure API key management.
- Learned prompt engineering.
- Learned exception handling.
- Built an interactive CLI application.

## Internship Details
- Program: Generative AI Internship
- Organization: SkillMe
- Week: 1
- Task: Your First LLM API Call

## Project Status
Caption generation implemented and tested.