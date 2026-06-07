import os
import json
import pandas as pd
from tqdm import tqdm
import sys

# Ensure script recognizes root app directory layout
sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from app.engine import execute_structured_inference

# Verify these names using: ollama list
TARGET_MODELS = [
    "phi3:mini",
    "llama3:latest",
    "gemma3:4b"
]

DATASET_PATH = os.path.join("data", "dataset.json")
OUTPUT_CSV_PATH = os.path.join(
    "data",
    "benchmarks_output.csv"
)


def main():

    print("=" * 70)
    print("STARTING AUTOMATED OFFLINE SLM INFERENCE BENCHMARK")
    print("=" * 70)

    if not os.path.exists(DATASET_PATH):
        print(f"Dataset not found: {DATASET_PATH}")
        return

    try:
        with open(
            DATASET_PATH,
            "r",
            encoding="utf-8"
        ) as f:
            payload_samples = json.load(f)

    except Exception as e:
        print(f"Failed to load dataset: {e}")
        return

    all_records = []

    for model in TARGET_MODELS:

        print(f"\nLoading model: {model}")

        print(
            "Running warmup...",
            end=" ",
            flush=True
        )

        warmup = execute_structured_inference(
            model,
            "Warmup prompt execution."
        )

        if not warmup["success"]:
            print("FAILED")
            print(
                f"Warmup Error: "
                f"{warmup['error']}"
            )
            continue

        print("DONE")

        for sample in tqdm(
            payload_samples,
            desc=f"Evaluating {model}"
        ):

            try:

                metrics = execute_structured_inference(
                    model_name=model,
                    text=sample["text"]
                )

                data = (
                    metrics["extracted_data"]
                    or {}
                )

                record = {
                    "Model": model,
                    "Sample_ID": sample.get(
                        "id",
                        0
                    ),
                    "Latency_Sec": metrics[
                        "latency_seconds"
                    ],
                    "RAM_Delta_MB": metrics[
                        "memory_delta_mb"
                    ],
                    "Extraction_Success": metrics[
                        "success"
                    ],
                    "Error": metrics[
                        "error"
                    ],
                    "Extracted_Companies_Count": len(
                        data.get(
                            "companies",
                            []
                        )
                    ),
                    "Extracted_Tech_Count": len(
                        data.get(
                            "technologies",
                            []
                        )
                    ),
                    "Sentiment_Value": data.get(
                        "sentiment_score",
                        0.0
                    )
                }

                all_records.append(record)

            except Exception as e:

                print(
                    f"\nFailed sample "
                    f"{sample.get('id', 'Unknown')}: "
                    f"{e}"
                )

    if not all_records:
        print(
            "\nNo benchmark records generated."
        )
        return

    df = pd.DataFrame(all_records)

    try:

        os.makedirs(
            "data",
            exist_ok=True
        )

        df.to_csv(
            OUTPUT_CSV_PATH,
            index=False
        )

    except Exception as e:
        print(
            f"Failed saving CSV: {e}"
        )
        return

    print("\n" + "=" * 70)
    print("BENCHMARK RUN COMPLETED")
    print("=" * 70)

    print(
        f"Results saved to: "
        f"{OUTPUT_CSV_PATH}"
    )

    summary_df = (
        df.groupby("Model")[
            [
                "Latency_Sec",
                "RAM_Delta_MB",
                "Extraction_Success"
            ]
        ]
        .mean()
        .round(3)
    )

    print("\nAggregated Summary:\n")
    print(summary_df)


if __name__ == "__main__":
    main()