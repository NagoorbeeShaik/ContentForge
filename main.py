import os
import json
import urllib.request
import urllib.error

from dotenv import load_dotenv
from history import ContentHistory
import prompts

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "openai/gpt-oss-120b"

history = ContentHistory()


def generate(prompt):
    url = "https://api.groq.com/openai/v1/chat/completions"

    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": prompts.SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={
    "Authorization": "Bearer " + API_KEY,
    "Content-Type": "application/json",
    "Accept": "application/json",
    "User-Agent": "ContentForge/1.0"
}
            
        
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["choices"][0]["message"]["content"]

    except urllib.error.HTTPError as e:
        print("API error:", e.code)
        print(e.read().decode("utf-8"))

    except urllib.error.URLError:
        print("Network error. Check your internet.")

    except Exception as e:
        print("Error:", e)

    return None


def main():
    if not API_KEY:
        print("GROQ_API_KEY missing in .env")
        return

    last_request = None

    while True:
        print("\n===== CONTENTFORGE =====")
        print("1. Caption")
        print("2. Tweet")
        print("3. Blog Outline")
        print("4. View History")
        print("5. Quit")
        print("6. Regenerate")

        choice = input("Enter choice: ").strip()

        if choice == "5":
            history.save()
            print("History saved. Goodbye!")
            break

        if choice == "4":
            history.view()
            continue

        if choice == "6":
            if not last_request:
                print("Generate content first.")
                continue

            kind, topic, tone, prompt = last_request
            prompt += "\nMake it shorter and use different wording."

        elif choice in ["1", "2", "3"]:
            topic = input("Enter topic: ").strip()
            tone = ""

            if choice == "1":
                kind = "Caption"
                tone = input("Enter tone: ").strip()
                prompt = prompts.caption(topic, tone)

            elif choice == "2":
                kind = "Tweet"
                prompt = prompts.tweet(topic)

            else:
                kind = "Blog Outline"
                prompt = prompts.blog_outline(topic)

        else:
            print("Invalid choice.")
            continue

        output = generate(prompt)

        if output:
            print("\nGenerated", kind)
            print(output)

            history.add(kind, topic, output, tone)
            history.save()

            last_request = (kind, topic, tone, prompt)

if __name__ == "__main__":
    main()
