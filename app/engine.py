import time
import psutil
import instructor
import urllib.request
import xml.etree.ElementTree as ET

from app.schemas import EntityExtraction


def fetch_live_tech_data(limit: int = 3) -> list:
    """
    Fetch live tech headlines from Hacker News RSS.
    Falls back to sample data if network access fails.
    """

    rss_url = "https://news.ycombinator.com/rss"

    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        req = urllib.request.Request(rss_url, headers=headers)

        with urllib.request.urlopen(req, timeout=10) as response:
            xml_data = response.read()

        root = ET.fromstring(xml_data)

        items = []

        for idx, item in enumerate(root.findall(".//item")):

            if idx >= limit:
                break

            title_elem = item.find("title")

            title = (
                title_elem.text.strip()
                if title_elem is not None and title_elem.text
                else ""
            )

            items.append(
                {
                    "id": idx + 1,
                    "text": title
                }
            )

        return items

    except Exception:
        return [
            {
                "id": 1,
                "text": "Google introduces open-weight Gemma 2 models with efficiency improvements."
            },
            {
                "id": 2,
                "text": "Anthropic updates Claude 3.5 Sonnet for computer-use tasks."
            },
            {
                "id": 3,
                "text": "Meta expands open-source Llama ecosystem for robotics."
            }
        ]


def execute_structured_inference(
    model_name: str,
    text: str
) -> dict:
    """
    Execute structured extraction using a local Ollama model.
    """

    process = psutil.Process()

    mem_start = process.memory_info().rss / (1024 * 1024)
    start_time = time.perf_counter()

    try:

        client = instructor.from_provider(
            f"ollama/{model_name}"
        )

        result = client.chat.completions.create(
            model=model_name,
            response_model=EntityExtraction,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Extract the following fields:\n"
                        "1. companies (list)\n"
                        "2. technologies (list)\n"
                        "3. sentiment_score (float between -1 and 1)\n\n"
                        "Return only structured data."
                    ),
                },
                {
                    "role": "user",
                    "content": text,
                },
            ],
            max_retries=2,
        )

        success = True
        error = None

    except Exception as e:

        result = None
        success = False
        error = str(e)

    end_time = time.perf_counter()

    mem_end = process.memory_info().rss / (1024 * 1024)

    latency = round(end_time - start_time, 4)
    memory_delta = round(mem_end - mem_start, 2)

    return {
        "model_name": model_name,
        "latency_seconds": latency,
        "memory_delta_mb": memory_delta,
        "success": success,
        "error": error,
        "extracted_data": (
            result.model_dump()
            if result
            else None
        ),
    }