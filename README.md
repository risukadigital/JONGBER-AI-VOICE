# Python LLM API Text Assistant

A simple terminal-based AI assistant built with Python and Google's Gemini API.

## Features

- Accepts questions through the terminal.
- Sends user prompts to the Gemini API.
- Displays AI-generated responses.
- Supports multiple questions in one session.
- Uses environment variables to protect the API key.

## Technologies

- Python
- Google Gen AI SDK
- Gemini API
- python-dotenv

## Requirements

- Python
- Gemini API key

## Installation

Install the required dependencies:

```bash
pip install python-dotenv google-genai
```

## Configuration

1. Create a `.env` file in the project directory.
2. Add your Gemini API key:

```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
```

3. Keep your real API key private. Never upload the `.env` file to GitHub.

## Run the Application

```bash
python main.py
```

Enter a question in the terminal to receive an AI response.

To exit the application, type:

```text
exit
```

## Project Status

Core functionality implemented and tested locally.

## Purpose

This project demonstrates basic LLM API integration using Python, including API key management, prompt submission, response handling, and terminal interaction.

## Author

RISUKA DIGITAL
