# ContentForge

## Prompt-Powered Content Generator

### Week 1 - Task 1: Your First LLM API Call

ContentForge is an AI-powered CLI application built using Python and the Groq API.

## Project Objective

Generate three short Instagram captions based on a user-entered topic.

## Features

- AI-powered caption generation
- Three caption options
- Emoji and hashtag support
- API error handling
- Secure API key management
- Quit option

## Technologies Used

- Python
- Groq API
- Llama 3.3 70B
- Python Dotenv
- Git and GitHub

## Project Structure

```text
ContentForge/
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation

### Step 1: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 2: Configure API key

Create a `.env` file and add:

```env
GROQ_API_KEY=your_api_key
```

### Step 3: Run the application

```bash
python main.py
```

## Sample Output

```text
Enter a topic: Friendship

Caption 1: Friends make life beautiful!
Caption 2: Memories with my favorite people.
Caption 3: Good vibes and great friendships!
```

## Security

The API key is stored in the `.env` file. The `.env` file must be excluded using `.gitignore`.

## Learning Outcomes

- Making an LLM API call
- Writing effective prompts
- Handling API errors
- Managing environment variables

## Internship Details

- Internship: SkillMe Generative AI Internship
- Project: ContentForge
- Week: 1
- Task: 1