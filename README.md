Local SLM Evaluation Platform
Executive Summary

Local SLM Evaluation Platform is an AI benchmarking system designed to evaluate and compare Small Language Models (SLMs) running entirely on local hardware through Ollama.

The platform automates data ingestion, structured information extraction, performance measurement, and visualization, enabling developers to analyze the trade-offs between model quality, latency, and resource consumption.

This project demonstrates practical experience in AI application development, model evaluation, backend engineering, and interactive analytics.


Core Capabilities
Automated Data Collection

The system retrieves live technology news headlines and uses them as benchmark inputs.

Structured Information Extraction

Models are evaluated on their ability to extract:

Companies
Technologies
Sentiment indicators

using schema-enforced outputs.

Performance Monitoring

Each inference execution tracks:

Response latency
Memory consumption
Success rate
Extraction statistics
Interactive Dashboard

Results are displayed through a Streamlit dashboard with:

Benchmark summaries
Comparative charts
Performance metrics
Extraction statistics



                ┌────────────────────┐
                │ Live News Sources  │
                └──────────┬─────────┘
                           │
                           ▼
                ┌────────────────────┐
                │ Data Collection    │
                └──────────┬─────────┘
                           │
                           ▼
                ┌────────────────────┐
                │ Ollama Models      │
                │ • Phi-3            │
                │ • Llama 3          │
                │ • Gemma            │
                └──────────┬─────────┘
                           │
                           ▼
                ┌────────────────────┐
                │ Structured Output  │
                │ Validation Layer   │
                └──────────┬─────────┘
                           │
                           ▼
                ┌────────────────────┐
                │ FastAPI Backend    │
                └──────────┬─────────┘
                           │
                           ▼
                ┌────────────────────┐
                │ Streamlit Dashboard│
                └────────────────────┘




 Category       | Technologies          |
| ------------- | --------------------- |
| AI Runtime    | Ollama                |
| Models        | Phi-3, Llama 3, Gemma |
| Backend       | FastAPI               |
| Validation    | Pydantic, Instructor  |
| Analytics     | Pandas                |
| Monitoring    | psutil                |
| Visualization | Streamlit, Plotly     |
| Language      | Python                |


Project Highlights
Built an end-to-end local AI evaluation pipeline
Implemented schema-driven information extraction
Developed REST APIs for benchmark orchestration
Created a real-time analytics dashboard
Automated benchmarking across multiple AI models
Evaluated model performance using quantitative metrics