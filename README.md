# AI Resume & Interview Assistant

Preparing for interviews often involves switching between different tools to review a resume, practice questions, and look up technical concepts. This project brings those activities together in a single Streamlit application.

The assistant lets users upload a resume, ask questions about it, receive suggestions for improvement, and practice HR or technical interviews. It also includes a voice interview mode, PDF chat, and image-based questions. The text-based features can be used with different AI providers instead of depending on a single model service.

## Features

- **Resume upload:** Extract text from PDF resumes or images using PyPDF and EasyOCR.
- **Resume chat:** Ask questions about the uploaded resume with the extracted text supplied as context.
- **ATS analysis:** Enter an optional target role and receive an AI-generated score, keyword suggestions, strengths, weaknesses, and recommendations. The report can be downloaded as Markdown.
- **HR interview:** Generate 3–10 practice questions, optionally personalized to the uploaded resume, and receive feedback on written answers.
- **Technical interview:** Practice Python, Java, data structures and algorithms, SQL, OOP, or DBMS at beginner, intermediate, or advanced difficulty.
- **Voice interview:** Listen to interview questions, record spoken answers, receive transcriptions and feedback, and move to the next question manually. Sessions can contain 1–10 questions.
- **PDF chat:** Upload a text-based PDF and ask questions about its contents.
- **Image chat:** Upload an image and ask questions about it using Gemini.
- **Chat history:** Review and filter logged text-based interactions, with an option to export them as JSON.
- **Settings:** Select a text AI provider and configure API keys.

## Tech stack

| Technology | Role |
| --- | --- |
| Python | Application logic |
| Streamlit, CSS | Multipage interface and styling |
| Groq, Cohere, OpenRouter, Hugging Face | Text generation |
| Google Gemini | Image understanding |
| Groq Whisper | Speech-to-text |
| Edge TTS | Spoken questions and feedback |
| EasyOCR, Pillow, NumPy | Image-based resume text extraction |
| PyPDF | PDF text extraction |
| Streamlit Mic Recorder | Browser microphone recording |

## How it works

The application extracts text from uploaded resumes or documents and provides that text to the selected language model alongside the user's question. Task-specific prompts handle resume analysis, interview question generation, and answer evaluation.

```mermaid
flowchart TD
    A[Streamlit interface] --> B[Resume or PDF upload]
    B --> C[PyPDF or EasyOCR]
    C --> D[Extracted text and user input]
    A --> D
    D --> E[Task-specific prompts]
    E --> F[Unified text provider client]
    F --> G[Groq / Cohere / OpenRouter / Hugging Face]
    G --> H[Response and session history]
    A --> I[Image Chat]
    I --> J[Gemini]
```

The voice interview follows a separate sequence:

1. Generate an HR question, optionally using the resume.
2. Convert the question to speech using Edge TTS.
3. Record the user's answer using the browser microphone.
4. Transcribe the recording using Groq Whisper.
5. Evaluate the answer through the selected text provider.
6. Display the feedback and convert it to audio.

## Project structure

```text
AI-Resume-Interview-Assistant/
├── .streamlit/
│   └── config.toml
├── assets/
│   └── style.css
├── pages/
│   ├── 1_Resume_Upload.py
│   ├── 2_Resume_Chat.py
│   ├── 3_ATS_Analysis.py
│   ├── 4_HR_Interview.py
│   ├── 5_Technical_Interview.py
│   ├── 6_AI_Voice_Interview.py
│   ├── 7_PDF_Chat.py
│   ├── 8_Chat_History.py
│   ├── 9_Image_Chat.py
│   └── 10_Settings.py
├── utils/
│   ├── __init__.py
│   ├── gemini_vision_utils.py
│   ├── groq_utils.py
│   ├── image_utils.py
│   ├── llm_provider_utils.py
│   ├── pdf_utils.py
│   ├── session_utils.py
│   ├── ui_utils.py
│   └── voice_utils.py
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

## Getting started

You will need Python, an internet connection, and an API key for the features you plan to use. A microphone is required for voice interviews.

1. Download the repository using GitHub's **Code > Download ZIP** option and extract it.
2. Open a terminal in the extracted folder containing `app.py`.
3. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   streamlit run app.py
   ```

5. Open `http://localhost:8501` if the browser does not open automatically.

EasyOCR may download its recognition models on first use. The initial startup can take longer as a result.

### API configuration

Open **Settings** in the sidebar, select a text provider, enter its API key, and save your settings. You do not need to configure every provider.

| Provider | Where to obtain a key | Used for |
| --- | --- | --- |
| Groq | [Groq Console](https://console.groq.com/keys) | Text generation and voice transcription |
| Cohere | [Cohere Dashboard](https://dashboard.cohere.com/) | Text generation |
| OpenRouter | [OpenRouter Keys](https://openrouter.ai/keys) | Text generation |
| Hugging Face | [Access Tokens](https://huggingface.co/settings/tokens) | Text generation |
| Gemini | [Google AI Studio](https://aistudio.google.com/apikey) | Image chat |

For voice interviews, configure a Groq key even if another provider is selected for text generation. Gemini requires a separate key entered in Settings for Image Chat.

The text provider credentials can also be supplied through environment variables or a local `.streamlit/secrets.toml` file:

```toml
GROQ_API_KEY = ""
COHERE_API_KEY = ""
OPENROUTER_API_KEY = ""
HF_TOKEN = ""
```

Fill only the values you need. Never commit a file containing real keys. Configured model identifiers are in `config.py` and `utils/gemini_vision_utils.py`; if a provider changes its model availability, update them to a supported model.

## Example usage

- Upload a resume and ask, "Which of my projects are most relevant to a Python developer role?"
- Run ATS Analysis with "Data Analyst" as the target role.
- Generate intermediate SQL questions and submit written answers for feedback.
- Start a voice interview with five questions and practice answering aloud.

## Current limitations

- ATS scores and interview feedback are generated by language models. They are practice aids, not verified hiring assessments or actual ATS results.
- PDF chat uses extracted text directly, rather than a vector database or retrieval-augmented generation (RAG). PDF extraction is capped at 50 pages; resume and PDF contexts are truncated to 20,000 and 30,000 characters respectively. Uploads are limited to 15 MB for resume/PDF pages.
- Chat history is session-based. Voice and image chat keep separate histories and are not included in the unified history export.
- Voice mode writes temporary audio files; automatic cleanup is not currently implemented.
- The application depends on external AI services. Uploaded content, prompts and recordings may be sent to the relevant providers, and API availability and usage limits vary. Use sample documents instead of confidential personal information when testing.
- API integration and deployment should be tested with the selected provider before publishing a live demo.

## Future improvements

- Add job-description-specific resume comparisons.
- Save interview progress and feedback across sessions.
- Add document retrieval and source citations for longer PDFs.
- Improve provider error handling, session isolation and temporary audio cleanup.

## Author

Hariprasad Reddy
