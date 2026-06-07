import json
import os
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)


def generate_automated_dataset():
    prompt = """
Generate exactly 5 corporate press-release style paragraphs.

Return a JSON array in this format:

[
  {
    "text": "...",
    "companies": ["Company A"],
    "technologies": ["AI"],
    "sentiment_score": 0.8
  }
]

Requirements:
- Generate 5 items.
- sentiment_score should be between -1 and 1.
- Output ONLY valid JSON.
- Do not include explanations.
- Do not use markdown code fences.
"""

    try:
        response = client.chat.completions.create(
            model="phi3:mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        content = response.choices[0].message.content.strip()

        print("\nMODEL OUTPUT:\n")
        print(content)
        print("\n-----------------\n")

        # Remove markdown code fences if present
        if content.startswith("```json"):
            content = content.replace("```json", "", 1)

        if content.startswith("```"):
            content = content.replace("```", "", 1)

        if content.endswith("```"):
            content = content[:-3]

        content = content.strip()

        # Parse JSON
        data = json.loads(content)

        # Add IDs
        for idx, item in enumerate(data):
            item["id"] = idx + 1

        # Create data directory
        os.makedirs("data", exist_ok=True)

        output_path = os.path.join(
            "data",
            "dataset.json"
        )

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(
                data,
                f,
                indent=2,
                ensure_ascii=False
            )

        print(
            f"Dataset generated successfully: {output_path}"
        )

    except json.JSONDecodeError as e:
        print("\nModel returned invalid JSON.")
        print(f"JSON Error: {e}")

        try:
            print("\nRaw model response:")
            print(content)
        except Exception:
            pass

    except Exception as e:
        print(
            f"Error generating dataset: {e}"
        )


if __name__ == "__main__":
    generate_automated_dataset()