"""
Flask server for the Emotion Detection web application.
Provides an endpoint to analyze text emotions using Watson NLP API.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_analyzer():
    """
    Analyze the emotions present in the text provided via the 'textToAnalyze' query parameter.
    Returns the dominant emotion and its score.
    """
    text_to_analyze = request.args.get('textToAnalyze')

    if not text_to_analyze:
        return "Please provide textToAnalyze parameter."

    response = emotion_detector(text_to_analyze)

    if response is None or "emotionPredictions" not in response:
        return "Invalid input! Try again."

    emotions = response["emotionPredictions"][0]["emotion"]
    dominant = max(emotions, key=emotions.get)

    return f"The text has been identified as {dominant} with a score of {emotions[dominant]}."


@app.route("/")
def render_index_page():
    """
    Render the application's home page.
    """
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
