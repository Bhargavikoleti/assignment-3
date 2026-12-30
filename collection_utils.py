import string
# Helper function to clean text
def clean_words(text):
    text = text.lower()
    for char in string.punctuation:
        if char != "'":
            text = text.replace(char, " ")
    return text.split()
# 1. Unique words
def unique_words(text):
    words = clean_words(text)
    return set(words)
# 2. Word frequencies
def word_frequencies(text):
    words = clean_words(text)
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq
# 3. Common words
def common_words(set_a, set_b):
    return set_a & set_b
# 4. Exclusive words
def exclusive_words(set_a, set_b):
    return set_a ^ set_b
# 5. Merge frequencies
def merge_frequencies(freq_a, freq_b):
    result = freq_a.copy()
    for word, count in freq_b.items():
        result[word] = result.get(word, 0) + count
    return result