Call Transcript Analyzer 🤖
A simple web application that uses the Groq API to analyze customer call transcripts, providing a concise summary and sentiment analysis. The results are displayed in the UI and saved to a CSV file for logging and further analysis.

Features
Simple Web Interface: A clean UI to paste and submit call transcripts for analysis.

AI-Powered Summary: Leverages the speed of the Groq API to generate a 2-3 sentence summary of the conversation.

Sentiment Analysis: Automatically classifies the customer's overall sentiment as Positive, Negative, or Neutral.

Data Persistence: Saves every analysis (transcript, summary, sentiment) to a local call_analysis.csv file.

Demo Flow
The application follows a simple input-process-output flow:

Input:

"Customer: Hi Alex, my new X-1 Pro laptop won't turn on. I just got it delivered yesterday and I've tried charging it for hours..."
Output:

Summary: "Customer’s new laptop won’t power on despite charging; after a failed reset, the agent arranges a next-day replacement and adds a $50 store credit, resolving the issue."

Sentiment: "Positive"

Saved: The result is appended as a new row in call_analysis.csv.

Tech Stack
Backend: Flask

AI Inference: Groq API (Llama 3)

Data Handling: Pandas

Configuration: python-dotenv

Setup and Installation
Follow these steps to get the application running locally.

1. Prerequisites
Python 3.7+

Git

A Groq API Key from the Groq Console

2. Clone the Repository
Bash

git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
cd YOUR_REPOSITORY_NAME
3. Create a Virtual Environment
It's highly recommended to use a virtual environment to manage project dependencies.

On macOS/Linux:

Bash

python3 -m venv .venv
source .venv/bin/activate
On Windows:

Bash

python -m venv .venv
.\.venv\Scripts\activate
4. Install Dependencies
Install all the required Python packages from requirements.txt.

Bash

pip install -r requirements.txt
5. Configure Environment Variables
Create a file named .env in the root of the project folder. This file will hold your secret API key.

GROQ_API_KEY="YOUR_API_KEY_HERE"
Replace "YOUR_API_KEY_HERE" with your actual key from the Groq Console.

6. Run the Application
Start the Flask development server.

Bash

python app.py
Usage
Once the server is running, open your web browser and navigate to http://127.0.0.1:5000.

Paste a call transcript into the text area.

Click the "Analyze Transcript" button.

The summary and sentiment will be displayed on the page.

A new entry will be added to the call_analysis.csv file in your project directory.