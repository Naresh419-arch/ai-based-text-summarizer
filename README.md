# AI-Based Text Summarizer Using Generative AI and Large Language Models



## 1. Project Overview



The AI-Based Text Summarizer is a Python-based web application that automatically generates concise summaries from lengthy text documents.



The application implements three summarization approaches:



1. **Extractive Summarization:** Uses TF-IDF, cosine similarity and TextRank (PageRank) to identify and select important sentences from the original text.

2. **Abstractive Summarization:** Uses the BART-large-CNN transformer model to generate human-readable summaries.

3. **LLM-Based Summarization:** Uses GPT-OSS 120B through the Groq API to generate summaries with configurable length, tone and output format.



The application provides a simple Streamlit interface for entering text, uploading documents, generating summaries and evaluating summary quality.



## 2. Objectives



- Develop an intelligent text summarization application.

- Implement extractive, abstractive and LLM-based summarization.

- Process PDF, DOCX and TXT documents.

- Support short, medium and long summary lengths.

- Generate summaries in different output formats.

- Measure summarization performance.

- Evaluate summary quality using ROUGE metrics.

- Provide a downloadable summary.



## 3. Technologies Used



| Technology | Purpose |

|---|---|

| Python | Main programming language |

| Streamlit | Web application interface |

| Scikit-learn | TF-IDF and cosine similarity |

| NumPy | Numerical processing |

| NetworkX | PageRank/TextRank graph ranking |

| PyTorch | Deep learning framework |

| Hugging Face Transformers | BART model integration |

| BART-large-CNN | Abstractive summarization |

| Groq API | LLM inference |

| GPT-OSS 120B | LLM-based summarization |

| pypdf | PDF text extraction |

| python-docx | DOCX text extraction |

| rouge-score | Summary evaluation |

| python-dotenv | Environment variable management |

| pytest | Automated testing |



## 4. System Architecture



The application follows a modular architecture.



1. **User Interface:** Streamlit accepts text or document uploads and displays results.

2. **Input Processing:** The file reader extracts text from supported document formats.

3. **Preprocessing:** Input text is cleaned and validated.

4. **Summarization Engine:** The selected summarization method is executed.

5. **Extractive Module:** Performs TF-IDF vectorization, cosine similarity and PageRank sentence ranking.

6. **Abstractive Module:** Uses BART-large-CNN to generate summaries.

7. **LLM Module:** Sends summarization requests to GPT-OSS 120B through Groq.

8. **Chunking Module:** Splits longer documents into smaller sections for processing.

9. **Evaluation Module:** Calculates word counts, compression reduction, execution time and ROUGE scores.

10. **Output:** Displays and allows downloading the generated summary.



## 5. Main Features



- Text input through the application.

- PDF, DOCX and TXT document uploads.

- Three summarization methods.

- Short, medium and long summary lengths.

- Adjustable sentence count for extractive summarization.

- LLM output formats: Paragraph, Bullet Points, Key Takeaways and TL;DR.

- Configurable LLM tone and temperature.

- Long-document chunking and multi-stage summarization.

- Automatic extractive fallback when BART or LLM processing fails.

- Summary download in TXT format.

- Original and summary word counts.

- Compression reduction percentage.

- Execution time measurement.

- ROUGE-1, ROUGE-2 and ROUGE-L evaluation.



## 6. Project Folder Structure



```text

AI-Based-Text-Summarizer/

│

├── app.py

├── requirements.txt

├── README.md

├── .env.example

├── .gitignore

│

├── summarizer/

│   ├── __init__.py

│   ├── preprocess.py

│   ├── extractive.py

│   ├── abstractive.py

│   ├── llm.py

│   ├── file_reader.py

│   ├── evaluation.py

│   ├── engine.py

│   └── chunking.py

│

├── sample_data/

│   ├── sample_article.txt

│   ├── sample_article.pdf

│   └── sample_article.docx

│

└── tests/

&#x20;   └── test_summarizer.py

```



## 7. Installation and Execution



### Step 1: Create a virtual environment



```cmd

python -m venv venv

```



### Step 2: Activate the virtual environment



```cmd

.\venv\Scripts\activate.bat

```



### Step 3: Install dependencies



```cmd

python -m pip install -r requirements.txt

```



### Step 4: Configure the Groq API key



Create a `.env` file in the project root directory.



Add:



```text

GROQ_API_KEY=your_groq_api_key_here

```



Replace the placeholder with a valid Groq API key. Never publish the actual key.



### Step 5: Run the application



```cmd

python -m streamlit run app.py

```



Open the local address displayed in the terminal, normally:



```text

http://localhost:8501

```



## 8. Testing



The project includes an automated pytest test suite covering:



- Text cleaning and validation.

- Empty and short input validation.

- Extractive summarization.

- Sentence count selection.

- Document chunking.

- Performance metric calculation.

- ROUGE evaluation.

- TXT extraction.

- PDF extraction.

- DOCX extraction.

- LLM fallback.

- Abstractive fallback.

- Invalid summarization method handling.



Run the tests using:



```cmd

python -m pytest -v

```



Latest verified result:



**15 tests passed in 21.66 seconds.**



Live BART and Groq summarization were also tested separately through the application and direct execution.



## 9. Performance Evaluation



The application measures:



- Original word count.

- Generated summary word count.

- Compression ratio.

- Compression reduction percentage.

- Execution time.



It also supports ROUGE-1, ROUGE-2 and ROUGE-L F1 evaluation against a user-provided reference summary.



One actual reference-summary evaluation produced:



| Metric | Observed score |

|---|---:|

| ROUGE-1 | 0.2938 |

| ROUGE-2 | 0.0861 |

| ROUGE-L | 0.2085 |



These are results from one sample evaluation, not universal model performance scores.



## 10. Limitations



- The application currently supports English text.

- Scanned PDFs requiring OCR are not supported.

- Image and audio summarization are not implemented.

- Groq-based summarization requires internet connectivity and a valid API key.

- BART inference runs locally and can be slower on CPU.

- Long-document processing depends on available system resources and API limits.

- Full-scale testing on documents containing 50,000 words has not yet been completed.



## 11. Future Enhancements



- Add OCR support for scanned PDF documents.

- Support additional languages.

- Improve long-document processing and optimization.

- Add comparison of summarization methods using larger evaluation datasets.

- Provide graphical performance comparisons.

- Explore additional transformer and large language models.



## 12. Conclusion



The AI-Based Text Summarizer combines traditional NLP techniques, transformer-based abstractive summarization and large language models in one web application.



It provides three different summarization approaches, document upload support, performance measurements and ROUGE-based evaluation. The implementation demonstrates how NLP and modern generative AI technologies can be used to reduce lengthy documents into concise and meaningful summaries.

