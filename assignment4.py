# 1. Merge Phonebooks
def merge_phonebooks(main, additional):
    result = main.copy()
    result.update(additional)
    return result
# 2. Count Words
def count_words(text):
    freq = {}
    words = text.lower().split()
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq
# 3. Invert Mapping
def invert_mapping(d):
    result = {}
    for key, value in d.items():
        result.setdefault(value, []).append(key)
    return result
# 4. Remove Entries
def remove_entries(d, keys_to_remove):
    result = d.copy()
    for key in keys_to_remove:
        result.pop(key, None)
    return result
# 5. Top N Frequencies
def top_n_frequencies(freq_dict, n):
    result = sorted(freq_dict.items(),
                    key=lambda item: item[1],
                    reverse=True)
    return result[:n]
# 6. Nested Lookup
def nested_lookup(data, path):
    current = data
    for key in path:
        if not isinstance(current, dict):
            return None
        current = current.get(key)
        if current is None:
            return None
    return current
# 1. Merge Phonebooks
main = {
    "Bhargavi": "9876543210",
    "Spandana": "9876543211"
}
additional = {
    "Bhargavi": "9999999999",
    "Ruthwik": "9876543212"
}
print("Merged Phonebook:", merge_phonebooks(main, additional))
# 2. Count Words
text = "Python is easy Python is powerful Python"
print("Word Frequencies:", count_words(text))
# 3. Invert Mapping
students = {
    "Bhargavi": "Python",
    "Spandana": "Java",
    "Ruthwik": "Python"
}
print("Inverted Mapping:", invert_mapping(students))
# 4. Remove Entries
phonebook = {
    "Bhargavi": "9876543210",
    "Spandana": "9876543211",
    "Ruthwik": "9876543212"
}
print("After Removing:", remove_entries(phonebook, ["Ravi", "John"]))
# 5. Top N Frequencies
frequencies = {
    "Python": 5,
    "Java": 3,
    "C": 2,
    "HTML": 4
}
print("Top 2 Frequencies:", top_n_frequencies(frequencies, 2))
# 6. Nested Lookup
data = {
    "student": {
        "details": {
            "name": "Bhargavi",
            "age": 21
        }
    }
}
print("Nested Lookup:", nested_lookup(data, ["student", "details", "name"]))