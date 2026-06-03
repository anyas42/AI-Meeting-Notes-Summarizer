from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

def summarize_text(text):

    prompt = f"""
    Summarize this meeting and provide action items:

    {text}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content