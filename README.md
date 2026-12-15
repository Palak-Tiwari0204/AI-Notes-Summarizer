# AI Notes Summarizer

A beginner-friendly web application that transforms study notes into concise summaries, key points, and revision questions using the **Google Gemini API**. It also uses **Python** to analyze text and extract useful statistics, keywords, and frequently used words.

## Features

- AI-generated summaries
- Automatic key point extraction
- Revision questions for self-assessment
- Word and sentence count
- Keyword extraction
- Most frequent words
- Reading time estimation
- Text statistics and analysis

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Node.js
- **AI Integration:** Google Gemini API
- **Text Analysis:** Python
- **Environment Variables:** dotenv

## Requirements

- Node.js 18 or newer
- Python 3
- Google Gemini API key

## Setup and Installation

1. Clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Install dependencies:

   ```bash
   npm install
   ```

5. Create a `.env` file in the project root.
6. Add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

7. Start the application:

   ```bash
   npm start
   ```

8. Open the application in your browser:

   [http://localhost:3000/?utm_source=chatgpt.com](http://localhost:3000/?utm_source=chatgpt.com)

**Note:** The localhost link works only when the application is running on your own computer.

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
└── .gitignore
```

## Security

- Keep your Gemini API key inside `.env`.
- Never upload `.env` to GitHub.
- `.gitignore` excludes private environment variables and `node_modules`.

## Author

Palak Tiwari

Computer Science and Engineering Student