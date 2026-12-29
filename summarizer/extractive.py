import re
import networkx as nx
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def split_sentences(text):
    """Split text into individual sentences."""
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def extractive_summary(text, num_sentences=3):
    """Generate an extractive summary using TF-IDF and TextRank."""

    sentences = split_sentences(text)

    if not sentences:
        raise ValueError("No sentences found in the input text.")

    if len(sentences) <= num_sentences:
        return " ".join(sentences)

    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        sentence_vectors = vectorizer.fit_transform(sentences)

        similarity_matrix = cosine_similarity(sentence_vectors)

        graph = nx.from_numpy_array(similarity_matrix)
        scores = nx.pagerank(graph, alpha=0.85)

        # Give a small bonus to sentences appearing earlier.
        total = len(sentences)
        for index in scores:
            position_bonus = 0.05 * (1 - index / total)
            scores[index] += position_bonus

        ranked_indices = sorted(
            scores,
            key=scores.get,
            reverse=True
        )

        selected_indices = sorted(ranked_indices[:num_sentences])

        return " ".join(sentences[index] for index in selected_indices)

    except ValueError:
        return " ".join(sentences[:num_sentences])
