"""
Module for detecting emotions using IBM Watson.
"""
# Import the requests library to make HTTP requests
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
    url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    myobj = {"raw_document": {"text": text_to_analyze}}
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    # Send a POST request to the IBM Watson service with the text to analyze
    response = requests.post(url, json=myobj, headers=header, timeout=30)
    # Return the response text from the service
    return response.text
