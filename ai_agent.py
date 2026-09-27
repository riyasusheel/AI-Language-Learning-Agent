from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def generate_vocabulary():
    prompt = """
    Give me one useful English vocabulary word for a college student.

    Give the response ONLY in this format:

    Word: [word]
    Meaning: [meaning]
    Example: [example sentence]

    Choose a different word each time.
    Keep the word moderately difficult but useful.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        if "429" in str(e):
            return "⚠️ AI request limit reached. Please wait and try again later."

        return "⚠️ Something went wrong while connecting to the AI."


def correct_grammar(sentence):
    prompt = f"""
    You are an English grammar tutor.

    Check the following sentence for grammar mistakes.

    Sentence:
    {sentence}

    Give the response in this format:

    Corrected:
    Explanation:
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        if "429" in str(e):
            return "⚠️ AI request limit reached. Please wait and try again later."

        return "⚠️ Something went wrong while connecting to the AI."


def conversation_reply(message, situation):
    prompt = f"""
    You are an English conversation practice partner.

    Situation:
    {situation}

    The student says:
    {message}

    Reply naturally and briefly, as if you are having a real conversation.

    Also help the student improve their English.
    If their sentence has a grammar mistake, gently mention the correction.

    Keep the conversation friendly and suitable for a college student.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        if "429" in str(e):
            return "⚠️ AI request limit reached. Please wait and try again later."

        return "⚠️ Something went wrong while connecting to the AI."


def generate_quiz():
    prompt = """
    Create one English vocabulary multiple-choice question for a college student.

    Give the response ONLY in this format:

    Question: [question]
    A: [option A]
    B: [option B]
    C: [option C]
    D: [option D]
    Answer: [A, B, C, or D]
    Explanation: [short explanation]

    Make the question moderately difficult and useful for improving English vocabulary.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        if "429" in str(e):
            return "⚠️ AI request limit reached. Please wait and try again later."

        return "⚠️ Something went wrong while connecting to the AI."