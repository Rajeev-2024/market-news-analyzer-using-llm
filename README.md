# Market News Analyzer using LLM

A Django web app that fetches the latest market news and uses a Large Language Model (via the Groq API) to analyze sentiment, summarize articles and answer finance questions.

## Features

- **Latest news**: scrapes recent financial headlines (with a fallback list if scraping fails)
- **Sentiment analysis**: classifies news text as Positive, Negative or Neutral
- **Summarization**: turns a long article into 3 concise bullet points
- **Q&A**: ask finance questions, optionally with article context
- **User system**: registration and login, with admin approval before a user can log in
- **Admin panel**: view registered users and activate them

## Tech Stack

- Python, Django
- Groq API (LLM)
- BeautifulSoup + lxml (web scraping)
- SQLite
- Tailwind CSS, JavaScript (Three.js, GSAP)

## Project Structure

```
market_news_analyzer_using_LLM/
├── admins/                      # Admin login, user approval views
├── users/                       # User models, forms, views, LLM and news helpers
│   ├── gemini_api.py            # Groq LLM client
│   └── news_scraper.py          # News scraper
├── templates/                   # HTML templates
├── market_news_analyzer_using_LLM/   # Project settings and URLs
├── manage.py
└── requirements.txt
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/market-news-analyzer-using-llm.git
cd market-news-analyzer-using-llm
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac / Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your Groq API key

Get a free key from [console.groq.com](https://console.groq.com) and set it as an environment variable. Never hardcode it in the code.

Windows (permanent):
```bash
setx GROQ_API_KEY "your_api_key"
```
Then close and reopen your terminal / VS Code.

PowerShell (current session only):
```powershell
$env:GROQ_API_KEY="your_api_key"
```

Mac / Linux:
```bash
export GROQ_API_KEY=your_api_key
```

### 5. Create the database

```bash
python manage.py migrate
```

### 6. Run the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## How to Use

1. Click **Register** and create a user account.
2. Go to **Admin** login (demo credentials: `admin` / `admin`) and open **Manage Users**.
3. Click **Activate** next to your user.
4. Log in as the user and use **Latest News** and the AI analysis tools (Sentiment, Summary, Q&A).

## Notes

- The admin login and plain-text password storage are for learning and demo purposes only. Do not use them as-is in production.
- News scraping depends on the source website, which may block or change its layout.

## Screenshots

## Screenshots

### Home Page
![Home](screenshots/home.png)

### Latest News
![News](screenshots/news.png)

### AI Analysis (Sentiment, Summary, Q&A)
![AI Analysis](screenshots/analysis.png)
![AI Analysis](screenshots/analysis2.png)

### Admin - Manage Users
![Admin](screenshots/admin.png)

## Author

**A Rajeev**