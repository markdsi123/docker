import os
import re
from collections import Counter
import socket

# Paths inside the container
DATA_PATH = "/home/data"
OUTPUT_PATH = "/home/data/output"
RESULT_FILE = os.path.join(OUTPUT_PATH, "result.txt")

# Function to read a file
def read_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

# Function to split text into words
def word_count(text):
    words = re.findall(r"\b\w+\b", text.lower())
    return words

# Handle contractions like I'm -> I am, can't -> can not
def split_contractions(text):
    text = re.sub(r"\'m", " am", text)
    text = re.sub(r"\'re", " are", text)
    text = re.sub(r"\'ve", " have", text)
    text = re.sub(r"\'ll", " will", text)
    text = re.sub(r"n\'t", " not", text)
    text = re.sub(r"\'d", " would", text)
    return text

# Get IP address of container
def get_ip_address():
    hostname = socket.gethostname()
    return socket.gethostbyname(hostname)

# Main script
def main():
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    # Read files
    if_text = read_file(os.path.join(DATA_PATH, "IF.txt"))
    always_text = read_file(os.path.join(DATA_PATH, "AlwaysRememberUsThisWay.txt"))

    # Count words
    if_words = word_count(if_text)
    always_words = word_count(always_text)

    total_if = len(if_words)
    total_always = len(always_words)
    grand_total = total_if + total_always

    # Top 3 words in IF.txt
    top3_if = Counter(if_words).most_common(3)

    # Handle contractions in AlwaysRememberUsThisWay.txt
    always_text_split = split_contractions(always_text)
    always_words_split = word_count(always_text_split)
    top3_always = Counter(always_words_split).most_common(3)

    # Container IP
    ip_address = get_ip_address()

    # Write results
    with open(RESULT_FILE, "w") as f:
        f.write("Word Count Results\n")
        f.write("====================\n\n")
        f.write(f"Total words in IF.txt: {total_if}\n")
        f.write(f"Total words in AlwaysRememberUsThisWay.txt: {total_always}\n")
        f.write(f"Grand total words: {grand_total}\n\n")
        f.write("Top 3 words in IF.txt:\n")
        for word, count in top3_if:
            f.write(f"{word}: {count}\n")
        f.write("\nTop 3 words in AlwaysRememberUsThisWay.txt (contractions split):\n")
        for word, count in top3_always:
            f.write(f"{word}: {count}\n")
        f.write(f"\nContainer IP Address: {ip_address}\n")

    # Print results to console
    with open(RESULT_FILE, "r") as f:
        print(f.read())

if __name__ == "__main__":
    main()