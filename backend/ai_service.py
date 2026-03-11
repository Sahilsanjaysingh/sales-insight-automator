from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_summary(data):

    try:
        prompt = f"""
        Analyze the following sales data and generate a professional business summary.

        Data:
        {data}

        Provide:
        - Key sales insights
        - Trends
        - Important observations
        """

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"AI generation failed: {str(e)}"