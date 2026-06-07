import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from fastapi import FastAPI
from app.engine import (
    execute_structured_inference,
    fetch_live_tech_data
)

app = FastAPI(
    title="Fully Automated Offline SLM Benchmarker"
)

TARGET_MODELS = [
    "phi3:mini",
    "llama3:latest",
    "gemma3:4b"
]


@app.post("/api/v1/auto-benchmark-pipeline")
async def run_automated_pipeline():

    live_samples = fetch_live_tech_data(limit=3)

    pipeline_records = []

    for model in TARGET_MODELS:

        for sample in live_samples:

            metrics = execute_structured_inference(
                model,
                sample["text"]
            )

            data = metrics["extracted_data"] or {}

            pipeline_records.append({
                "Model": model,
                "Sample_Text": sample["text"],
                "Latency_Sec": metrics["latency_seconds"],
                "RAM_Delta_MB": metrics["memory_delta_mb"],
                "Success": metrics["success"],
                "Error": metrics["error"],
                "Companies_Found": len(data.get("companies", [])),
                "Tech_Found": len(data.get("technologies", []))
            })

    return {
        "status": "success",
        "results": pipeline_records
    }