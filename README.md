# AI Telephone Assistant

This project is an AI-powered real-time phone assistant that can handle telephone calls using VideoSDK and Google's Gemini. It utilizes the `gemini-2.5-flash-native-audio-preview` model for low-latency, natural auditory responses.

## Repository Contents

* `main.py`: The worker script that initializes the AI agent (`MyTelephonyAgent`), configures the Gemini live connection, and registers it with VideoSDK to handle calls.
* `dial.py`: A script to trigger an outbound SIP call using the VideoSDK API. It targets a configured gateway to route phone calls to the registered agent.
* `requirements.txt`: Python package dependencies.
* `.env`: Configuration file for environment variables (ignored by git; you must supply your own).

## Requirements

- Python 3.8+
- Active VideoSDK account with an outbound SIP Gateway config (e.g., Twilio)
- Google API Key (for Gemini)

## Setup

1. **Clone this repository**
   ```bash
   git clone https://github.com/Darsh-35/ai-telephone-assistant.git
   cd ai-telephone-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**
   Create a `.env` file in the root folder and add your Google API key:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

4. **Update Dialer Configuration**
   In `dial.py`, set up your VideoSDK token, Target Phone Number, Twilio Number, and Gateway ID accordingly.

## Usage

**1. Run the Voice Agent**

Start the agent server locally. It registers itself with the ID `MyTelephonyAgent`.
```bash
python main.py
```

**2. Make an Outbound Call**

Once the agent is running properly, use the dial script to initiate a call:
```bash
python dial.py
```
