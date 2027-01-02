import json
from datetime import datetime

class ContentHistory:
    def __init__(self):
        self.entries = []
        self.load()

    def add(self, content_type, topic, output, tone=""):
        self.entries.append({
            "type": content_type,
            "topic": topic,
            "output": output,
            "tone": tone,
            "timestamp": datetime.now().isoformat()
        })

    def view(self):
        if not self.entries:
            print("No history available.")
            return

        for i, item in enumerate(self.entries, 1):
            print("\n", i, item["type"])
            print("Topic:", item["topic"])
            print("Time:", item["timestamp"])
            print("Output:", item["output"])

    def save(self):
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(self.entries, f, indent=4,
                      ensure_ascii=False)

    def load(self):
        try:
            with open("history.json", "r", encoding="utf-8") as f:
                self.entries = json.load(f)
        except FileNotFoundError:
            self.entries = []