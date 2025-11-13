from stats import word_count
from stats import symbol_counter
from stats import sorted_results
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

file_path = sys.argv[1]

def main(file_path):
    text = get_book_text(file_path)
    total_words = word_count(text)
    print("============BOOKBOT============")
    subscript = f"Analyzing book found at {file_path}..."
    print(subscript)
    print("-----------Word count-----------")
    message = f"Found {total_words} total words"
    print(message)
    print("--------- Character Count -------")
    char_dict = symbol_counter(text)
    sort_dict = sorted_results(char_dict)
    for entry in sort_dict:
        l = entry["char"]
        c = entry["num"]
        if l.isalpha():
            tally = f"{l}: {c}"
            print(tally)
    print("============= END =============")



def get_book_text(file_path):
    with open(file_path) as f:
        text = f.read()
        return text   




main(file_path)
