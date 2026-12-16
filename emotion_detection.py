"""
Module for detecting emotions using IBM Watson.
"""

import json
import requests


def emotion_detector(text_to_analyze):
    """
    Analyze the emotions present in the given text.

    Args:
        text_to_analyze (str): Text to analyze.

    Returns:
        str: Response from the IBM Watson emotion detection service.
    """
    # URL and headers of the emotion detection service
    url = url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    myobj = {"raw_document": {"text": text_to_analyze}}

    header = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    response = requests.post(url, json=myobj, headers=header, timeout=30)

    # Convert response text into a Python dictionary
    formatted_response = json.loads(response.text)

    # Extract emotions
    emotions = formatted_response['emotionPredictions'][0]['emotion']

    # Find the dominant emotion
    dominant_emotion = max(emotions, key=emotions.get)

    # Add dominant emotion to the existing dictionary
    emotions['dominant_emotion'] = dominant_emotion

    # Return the complete dictionary
    return emotions
