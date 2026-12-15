# AI Notes Summarizer

A beginner-friendly web application that transforms study notes into concise summaries, key points, and revision questions using the **Google Gemini API**. It also uses **Python** to analyze text and extract useful statistics, keywords, and frequently used words.

## Features

- **AI-Generated Summaries:** Converts lengthy notes into concise summaries.
- **Key Point Extraction:** Highlights important concepts from study material.
- **Revision Questions:** Generates questions to help users test their understanding.
- **Text Analysis:** Calculates word count, sentence count, paragraph count, and character count.
- **Keyword Extraction:** Identifies important words from the notes.
- **Word Frequency Analysis:** Displays the most frequently used words.
- **Reading Time Estimation:** Estimates how long the notes will take to read.
- **Vocabulary Statistics:** Calculates average word length, vocabulary diversity, and other text metrics.

## Technologies Used

| Technology | Purpose |
|---|---|
| HTML | Web page structure |
| CSS | Styling and layout |
| JavaScript | Frontend functionality |
| Node.js | Backend server |
| Google Gemini API | AI-powered summarization and question generation |
| Python | Text analysis and keyword extraction |
| dotenv | Environment variable management |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
AI-Notes-Summarizer/
│
├── public/
│   └── index.html
│
├── server.js
├── text_analyzer.py
├── package.json
├── package-lock.json
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Node.js 18 or newer
- Python 3
- Google Gemini API key
- Git (optional, for cloning the repository)

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/Palak-Tiwari0204/AI-Notes-Summarizer.git
```

**2. Navigate to the project directory**

```bash
cd AI-Notes-Summarizer
```

**3. Install Node.js dependencies**

```bash
npm install
```

**4. Configure environment variables**

Create a `.env` file in the project root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your actual API key.

**5. Start the application**

```bash
npm start
```

**6. Open the application**

Visit the following link in your browser:

[http://localhost:3000/?utm_source=chatgpt.com](http://localhost:3000/?utm_source=chatgpt.com)

**Note:** The application must be running on your local computer for this link to work. It is not a publicly accessible deployment link.

## How It Works

1. The user pastes study notes into the text area.
2. The frontend sends the notes to the Node.js backend.
3. The backend sends the notes to the Google Gemini API for summarization, key point extraction, and revision question generation.
4. The backend also runs the Python script to analyze the text.
5. The results from both integrations are returned to the frontend.
6. The application displays the AI-generated content and Python text analysis together.

## Security

- Store your actual Gemini API key only in the `.env` file.
- Never upload `.env` to GitHub.
- The `.gitignore` file excludes `.env` and `node_modules/`.
- The `.env.example` file provides a placeholder for environment variable configuration.

## Author

**Palak Tiwari**

Computer Science and Engineering Student

GitHub: [Palak-Tiwari0204](https://github.com/Palak-Tiwari0204)