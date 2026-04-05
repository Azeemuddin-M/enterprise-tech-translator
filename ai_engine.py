import os
from groq import Groq

class TechTranslator:
    def __init__(self, api_key):
        # Initialize the connection to the AI Cloud
        os.environ["GROQ_API_KEY"] = api_key
        self.client = Groq()
        self.model_name = "llama-3.1-8b-instant"

    def translate(self, text, audience, creativity):
        # Dynamic Prompt Engineering based on the UI inputs
        system_prompt = f"You are an expert translator. Summarize the technical text specifically for this audience: {audience}. Keep it to two sentences maximum."
        
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                temperature=creativity, 
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": text}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: Could not connect to the AI. Details: {e}"