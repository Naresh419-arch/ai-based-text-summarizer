import time
import streamlit as st

from summarizer.engine import summarize_text
from summarizer.file_reader import extract_text
from summarizer.evaluation import calculate_rouge


st.set_page_config(
    page_title="AI-Based Text Summarizer",
    page_icon="📝",
    layout="wide"
)


st.title("📝 AI-Based Text Summarizer")
st.caption(
    "An intelligent text summarization system using "
    "Extractive, Abstractive and Large Language Models."
)


# Sidebar settings
st.sidebar.header("Summarization Settings")

method = st.sidebar.selectbox(
    "Choose Summarization Method",
    ["Extractive", "Abstractive", "LLM"]
)

length = st.sidebar.selectbox(
    "Summary Length",
    ["short", "medium", "long"],
    index=1
)

num_sentences = 3
output_format = "Paragraph"
tone = "Professional"
temperature = 0.3

if method == "Extractive":
    num_sentences = st.sidebar.slider(
        "Number of sentences",
        min_value=1,
        max_value=15,
        value=3
    )

elif method == "LLM":
    output_format = st.sidebar.selectbox(
        "Output Format",
        ["Paragraph", "Bullet points", "Key takeaways", "TL;DR"]
    )

    tone = st.sidebar.selectbox(
        "Summary Tone",
        ["Professional", "Simple", "Academic", "Formal"]
    )

    temperature = st.sidebar.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.3,
        step=0.1
    )


# Input section
st.header("1. Provide Your Text")

input_method = st.radio(
    "Choose input type",
    ["Paste Text", "Upload Document"],
    horizontal=True
)

original_text = ""

if input_method == "Paste Text":
    original_text = st.text_area(
        "Enter or paste your text here",
        height=300,
        placeholder="Paste your article or document text..."
    )

else:
    uploaded_file = st.file_uploader(
        "Upload PDF, DOCX or TXT",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file is not None:
        try:
            original_text = extract_text(uploaded_file)
            st.success("Document text extracted successfully.")
        except Exception as error:
            st.error(f"File extraction failed: {error}")


if original_text:
    st.caption(f"Input word count: {len(original_text.split())}")


# Summarization section
st.header("2. Generate Summary")

if st.button("Generate Summary", type="primary", use_container_width=True):

    if not original_text.strip():
        st.warning("Please enter text or upload a document.")

    else:
        try:
            with st.spinner("Generating your summary..."):

                result = summarize_text(
                    original_text,
                    method=method,
                    length=length,
                    num_sentences=num_sentences,
                    output_format=output_format,
                    tone=tone,
                    temperature=temperature
                )

            st.session_state["summary_result"] = result
            st.session_state["original_text"] = original_text

        except Exception as error:
            st.error(f"Summarization failed: {error}")


# Results section
if "summary_result" in st.session_state:

    result = st.session_state["summary_result"]
    summary = result["summary"]
    metrics = result["metrics"]

    st.divider()
    st.header("3. Generated Summary")

    if result["fallback_used"]:
        st.warning(
            "The selected method was unavailable. "
            "Extractive summarization was used as a fallback."
        )

    st.text_area(
        "Summary Output",
        value=summary,
        height=250
    )

    st.download_button(
        label="Download Summary (.txt)",
        data=summary,
        file_name="generated_summary.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.header("4. Performance Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Original Words", metrics["original_words"])
    col2.metric("Summary Words", metrics["summary_words"])
    col3.metric(
        "Compression Reduction",
        f'{metrics["compression_percentage"]}%'
    )
    col4.metric(
        "Execution Time",
        f'{metrics["execution_time"]} sec'
    )

    st.caption(f"Selected method: {result['method']}")

    st.header("5. ROUGE Evaluation")

    reference_summary = st.text_area(
        "Enter a reference summary (optional)",
        height=120,
        placeholder="Paste a human-written reference summary here..."
    )

    if st.button("Calculate ROUGE Scores"):

        if not reference_summary.strip():
            st.warning("Please enter a reference summary.")

        else:
            try:
                rouge_scores = calculate_rouge(
                    reference_summary,
                    summary
                )

                rouge_col1, rouge_col2, rouge_col3 = st.columns(3)

                rouge_col1.metric(
                    "ROUGE-1",
                    rouge_scores["ROUGE-1"]
                )

                rouge_col2.metric(
                    "ROUGE-2",
                    rouge_scores["ROUGE-2"]
                )

                rouge_col3.metric(
                    "ROUGE-L",
                    rouge_scores["ROUGE-L"]
                )

            except Exception as error:
                st.error(f"ROUGE evaluation failed: {error}")


st.divider()

st.caption(
    "AI-Based Text Summarizer | MCA Major Project | "
    "Python, Streamlit, Transformers and Groq"
)
