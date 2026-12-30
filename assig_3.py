import collection_utils
text1 = """
Python is easy to learn.
Python is powerful and useful.
I love Python programming.
"""
text2 = """
Python is a powerful language.
Programming is interesting.
I love learning Python.
"""
# Unique words
set_a = collection_utils.unique_words(text1)
set_b = collection_utils.unique_words(text2)
print("Unique words 1:", set_a)
print("Unique words 2:", set_b)
# Word frequencies
freq_a = collection_utils.word_frequencies(text1)
freq_b = collection_utils.word_frequencies(text2)
print("Frequencies 1:", freq_a)
print("Frequencies 2:", freq_b)
# Common words
print("Common words:", collection_utils.common_words(set_a, set_b))
# Exclusive words
print("Exclusive words:", collection_utils.exclusive_words(set_a, set_b))
# Merged frequencies
print("Merged frequencies:", collection_utils.merge_frequencies(freq_a, freq_b))