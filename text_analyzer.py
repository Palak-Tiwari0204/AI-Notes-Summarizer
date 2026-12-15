
import sys
import json
import re
from collections import Counter

STOP_WORDS = {
    "the", "is", "are", "a", "an", "and", "or", "but",
    "in", "on", "at", "to", "of", "for", "with", "by",
    "as", "it", "this", "that", "these", "those", "was",
    "were", "be", "been", "being", "from", "has", "have",
    "had", "do", "does", "did", "can", "could", "will",
    "would", "should", "may", "might", "must", "we",
    "they", "he", "she", "you", "i", "their", "there",
    "which", "who", "what", "when", "where", "how",
    "its", "also", "than", "then", "not", "into"
}


def get_words(text):
    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())


def get_sentences(text):
    return [
        s.strip()
        for s in re.split(r'[.!?]+', text)
        if s.strip()
    ]


def get_paragraphs(text):
    return [
        p.strip()
        for p in re.split(r'\n\s*\n', text)
        if p.strip()
    ]


def remove_stop_words(words):
    return [
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    ]


def word_frequency(words):
    return Counter(words).most_common(5)


def extract_keywords(words):
    filtered = remove_stop_words(words)
    return [word for word, count in Counter(filtered).most_common(10)]


def reading_time(word_count):
    return max(1, round(word_count / 200))


def analyze(text):
    words = get_words(text)
    sentences = get_sentences(text)
    paragraphs = get_paragraphs(text)

    filtered = remove_stop_words(words)

    word_count = len(words)
    sentence_count = len(sentences)
    paragraph_count = len(paragraphs)

    unique_words = len(set(words))

    average_word_length = (
        round(sum(len(word) for word in words) / word_count, 2)
        if word_count else 0
    )

    average_sentence_length = (
        round(word_count / sentence_count, 2)
        if sentence_count else 0
    )

    vocabulary_diversity = (
        round(unique_words / word_count, 2)
        if word_count else 0
    )

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "paragraph_count": paragraph_count,
        "character_count": len(text),
        "unique_words": unique_words,
        "average_word_length": average_word_length,
        "average_sentence_length": average_sentence_length,
        "vocabulary_diversity": vocabulary_diversity,
        "longest_word": max(words, key=len) if words else "",
        "reading_time": reading_time(word_count),
        "frequent_words": word_frequency(filtered),
        "keywords": extract_keywords(words)
    }


if __name__ == "__main__":
    try:
        data = json.load(sys.stdin)
        notes = data.get("notes", "")

        result = analyze(notes)

        print(json.dumps(result))

    except Exception as error:
        print(json.dumps({"error": str(error)}))
        sys.exit(1)
