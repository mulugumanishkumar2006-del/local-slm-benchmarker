import streamlit as st
import pandas as pd
import plotly.express as px
import requests

st.set_page_config(
    page_title="Automated SLM Core",
    page_icon="⚙️",
    layout="wide"
)

FASTAPI_AUTO_URL = (
    "http://127.0.0.1:8000/api/v1/auto-benchmark-pipeline"
)

st.title("⚙️ Fully Automated Offline SLM Processor")
st.markdown(
    "Benchmark local Ollama models on live technology news feeds."
)

if st.button(
    "🔄 Trigger Real-time Fetch & Benchmarking Matrix",
    type="primary"
):

    with st.spinner(
        "Fetching feeds and benchmarking models..."
    ):

        try:

            response = requests.post(
                FASTAPI_AUTO_URL,
                timeout=300
            )

            response.raise_for_status()

            payload = response.json()

            if "results" not in payload:
                st.error(
                    "API response missing 'results' field."
                )
                st.json(payload)
                st.stop()

            raw_results = payload["results"]

            if not raw_results:
                st.warning(
                    "No benchmark results returned."
                )
                st.stop()

            df = pd.DataFrame(raw_results)

            st.success(
                "Benchmark cycle completed successfully."
            )

            # Metrics
            st.subheader("Summary Metrics")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Models Tested",
                    df["Model"].nunique()
                )

            with col2:
                st.metric(
                    "Samples Processed",
                    len(df)
                )

            with col3:
                success_rate = (
                    df["Success"].mean() * 100
                )
                st.metric(
                    "Success Rate",
                    f"{success_rate:.1f}%"
                )

            st.divider()

            # Charts
            col1, col2 = st.columns(2)

            with col1:

                st.markdown(
                    "### Average Latency (seconds)"
                )

                avg_latency = (
                    df.groupby("Model")["Latency_Sec"]
                    .mean()
                    .reset_index()
                )

                fig_lat = px.bar(
                    avg_latency,
                    x="Model",
                    y="Latency_Sec",
                    color="Model"
                )

                st.plotly_chart(
                    fig_lat,
                    use_container_width=True
                )

            with col2:

                st.markdown(
                    "### Average Memory Usage (MB)"
                )

                avg_ram = (
                    df.groupby("Model")["RAM_Delta_MB"]
                    .mean()
                    .reset_index()
                )

                fig_ram = px.bar(
                    avg_ram,
                    x="Model",
                    y="RAM_Delta_MB",
                    color="Model"
                )

                st.plotly_chart(
                    fig_ram,
                    use_container_width=True
                )

            # Sentiment Chart
            if "Sentiment" in df.columns:

                st.markdown(
                    "### Average Sentiment Score"
                )

                sentiment_df = (
                    df.groupby("Model")["Sentiment"]
                    .mean()
                    .reset_index()
                )

                fig_sentiment = px.bar(
                    sentiment_df,
                    x="Model",
                    y="Sentiment",
                    color="Model"
                )

                st.plotly_chart(
                    fig_sentiment,
                    use_container_width=True
                )

            st.divider()

            st.subheader(
                "Extracted Content & Performance Audit"
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to FastAPI backend.\n\n"
                "Start the backend first:\n"
                "uvicorn app.main:app --reload"
            )

        except Exception as e:

            st.error(f"Unexpected error: {e}")