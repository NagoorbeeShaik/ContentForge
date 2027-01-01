from groq import Groq
from dotenv import load_dotenv
import os
import time

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_caption(topic, tone="casual"):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a social media caption generator."
                },
                {
                    "role": "user",
                    "content": (
                        f"Write 3 short, unique Instagram captions "
                        f"about {topic} in a {tone} tone. "
                        "Include emojis and relevant hashtags."
                    )
                }
            ]
        )

        return response.choices[0].message.content

    except Exception:
        return "Unable to generate captions. Check your API key or internet connection."


print("===== ContentForge AI =====")
print("Type quit to exit.")

while True:
    topic = input("\nEnter your topic: ").strip()

    if topic.lower() == "quit":
        print("Thank you for using ContentForge AI!")
        break

    if not topic:
        print("Please enter a valid topic.")
        continue

    tone = input("Enter tone (funny/professional/casual): ").strip()

    if tone not in ["funny", "professional", "casual"]:
        tone = "casual"

    print("\n===== Generated Captions =====\n")
    print(generate_caption(topic, tone))

    time.sleep(1)