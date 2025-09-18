import os 
import json
import pandas as pd
from flask import Flask, render_template, request
from groq import Groq
from dotenv import load_dotenv

# loading api key from .env file
load_dotenv()

app = Flask(__name__)

try:
    groq_api_key= os.environ.get("GROQ_API_KEY")
    if not groq_api_key:
        raise ValueError("Api key not found")
    client= Groq(api_key=groq_api_key)
except ValueError as e:
    print(f"Error: {e}")
    client= None

SAMPLE_TRANSCRIPT = """
Agent: Thank you for calling Tech Support, this is Alex. How can I help you today?
Customer: Hi Alex, my new X-1 Pro laptop won't turn on. I just got
"""

def analyze_transcript(transcript: str)-> dict:
    """
    Analyzes the given customer support transcript and extracts key information.
    """
    if not client:
        return{
            "summary": "Groq client not initialized. We missing API key.",
            "sentiment":"Unknown",
        }
    
    chat_completion= client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert AI assistant for analyzing customer call transcripts. "
                    "Your task is to provide a concise summary and determine the customer's overall sentiment. "
                    "Respond ONLY with a JSON object containing 'summary' and 'sentiment' keys. "
                    "The sentiment must be one of these three options: Positive, Negative, or Neutral."
                ),
            },
            {
                "role": "user",
                "content": f"Analyze the following transcript and provide a 2-3 sentence summary and the overall customer sentiment.\n\nTranscript:\n\"\"\"\n{transcript}\n\"\"\"",
            },
        ],
        model = "moonshotai/kimi-k2-instruct-0905",
        temperature=0.2,
        max_tokens=300,
        response_format={"type":"json_object"},
    )
    try:
        response_json = json.loads(chat_completion.choices[0].message.content)
        return response_json
    except (json.JSONDecodeError, KeyError) as e:
        print(f"Error parsing LLM response: {e}")
        return{
            'summary': "Could not parse response.",
            'sentiment':'Error',
        }
    
def save_to_csv(transcript: str, summary:str, sentiment: str, filename="call_analysis.csv"):
    """
    Saves the analysis output to a CSV file.
    Appends the data if the file already exists.
    """
    file_exists = os.path.isfile(filename)
    df = pd.DataFrame({
        'Transcript': [transcript],
        'Summary': [summary],
        'Sentiment': [sentiment]
    })
    
    # If the file doesn't exist, write with header. Otherwise, append without header.
    df.to_csv(filename, mode='a', header=not file_exists, index=False)
    print(f"Successfully saved to {filename}")
@app.route("/", methods=["GET", "POST"])
def index():
    # Initialize variables to pass to the template
    transcript = SAMPLE_TRANSCRIPT.strip()
    summary = ""
    sentiment = ""
    file_saved = False

    if request.method == "POST":
        # Get transcript from the form
        transcript = request.form["transcript"]
        
        if transcript:
            # Call the analysis function
            analysis_result = analyze_transcript(transcript)
            summary = analysis_result.get("summary", "N/A")
            sentiment = analysis_result.get("sentiment", "N/A")
            
            # Save the results to CSV
            if summary != "N/A":
                save_to_csv(transcript, summary, sentiment)
                file_saved = True

    # Render the page with the results
    return render_template(
        "index.html",
        transcript=transcript,
        summary=summary,
        sentiment=sentiment,
        file_saved=file_saved
    )


if __name__ == "__main__":
    # Runs the Flask app
    app.run(debug=True)
