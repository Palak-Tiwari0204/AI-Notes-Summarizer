# AI Notes Summarizer

An AI-powered web application that transforms lengthy study notes into concise summaries, key points, and revision questions using the **Google Gemini API**.

The project aims to make learning easier and more efficient by helping students understand and revise their study material in less time.

## Features

- **AI-Powered Summaries:** Converts lengthy notes into short, easy-to-understand summaries.
- **Key Points Extraction:** Identifies important concepts and information from the notes.
- **Revision Questions:** Generates questions and answers to help students test their understanding.
- **Simple User Interface:** Easy-to-use interface for entering and summarizing study notes.
- **Secure API Integration:** Keeps the Gemini API key in environment variables instead of exposing it in frontend code.

## Tech Stack

| Technology | Purpose |
|---|---|
| HTML | Structure of the application |
| CSS | Styling and user interface |
| JavaScript | Frontend functionality |
| Node.js | Backend server |
| Google Gemini API | AI-powered summarization |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
AI-Notes-Summarizer/
│
├── public/
│   └── index.html
│
├── server.js
├── package.json
├── package-lock.json
├── .gitignore
├── README.md
└── .env (not uploaded to GitHub)
```

## Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Palak-Tiwari0204/AI-Notes-Summarizer.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Notes-Summarizer
```

### 3. Install Dependencies

```bash
npm install
```

### 4. Get a Gemini API Key

- Visit [Google AI Studio](https://aistudio.google.com/apikey).
- Create a Gemini API key.
- Keep your API key private.

### 5. Configure Environment Variables

Create a file named `.env` in the root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace `your_gemini_api_key_here` with your actual API key.

**Important:** Never upload your `.env` file or share your API key publicly.

### 6. Start the Application

```bash
npm start
```

### 7. Open in Browser

Visit:

```text
http://localhost:3000
```

You can now enter your study notes and generate summaries, key points, and revision questions.

## How It Works

1. The user enters or pastes study notes into the application.
2. The frontend sends the notes to the Node.js backend.
3. The backend securely communicates with the Google Gemini API.
4. Gemini processes the notes and generates structured output.
5. The application displays the summary, key points, and revision questions.

## Future Improvements

- Support for uploading PDF and DOCX files.
- Download summaries as PDF.
- Save previous summaries.
- Add different summarization lengths.
- Improve the user interface and user experience.

## Author

**Palak Tiwari**

Computer Science and Engineering Student

- GitHub: [Palak-Tiwari0204](https://github.com/Palak-Tiwari0204)

---

If you find this project useful, consider giving the repository a ⭐ on GitHub!

