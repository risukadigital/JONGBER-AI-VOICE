# JONGBER AI VOICE

An AI voice assistant project developed by RISUKA DIGITAL.

JONGBER AI VOICE aims to build an interactive AI assistant capable of understanding user input and responding naturally through voice.

## Project Overview

This project is being developed incrementally through development batches (BETs).

BET 1 focused on establishing the core AI foundation using Python and Google's Gemini API.

## BET 1 — Foundation Completed

### Implemented Features

- Accepts user questions through the terminal.
- Sends prompts to Google's Gemini API.
- Displays AI-generated responses.
- Supports multiple questions in one session.
- Loads API credentials from environment variables.
- Successfully tested basic AI response and follow-up interaction.

### Technologies

- Python
- Google Gen AI SDK
- Gemini API
- python-dotenv
- LiveKit Agents
- LiveKit Google Plugin

### Current Development Status

**BET 1: Foundation Completed**

The text-based AI assistant is functional and has been tested locally.

The following voice capabilities have not yet been implemented:

- Microphone speech input.
- AI-generated spoken responses.
- Integrated two-way voice conversation.

These capabilities are planned for BET 2.

## Requirements

- Python
- Google Gemini API key

## Installation

Install the required Python packages:

```bash
python -m pip install python-dotenv google-genai
```

LiveKit Agents and its Google plugin were installed and tested during BET 1.

## Configuration

1. Create a `.env` file in the project directory.
2. Add your Gemini API key:

```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
```

3. Keep your real API key private. Never upload the `.env` file to GitHub.

## Run the Text Assistant

```bash
python main.py
```

Enter a question in the terminal to receive an AI-generated response.

To exit the application, type:

```text
exit
```

## Development Roadmap

- BET 1 — AI foundation and text interaction.
- BET 2 — Voice input and spoken AI responses.
- Future BETs — Integrated conversation, evaluation, improvements, and product development.

## Purpose

JONGBER AI VOICE is an ongoing AI assistant development project focused on building a functional foundation, implementing voice interaction, and evaluating future product opportunities.

## Author

RISUKA DIGITAL
