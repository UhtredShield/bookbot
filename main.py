from stats import get_num_words
from stats import num_of_appearances
import sys

if len(sys.argv) == 1:
    print ("Usage: python3 main.py <path_to_book>")
    sys.exit(1)


def main():
    file_path = sys.argv[1]
    number_of_words = get_num_words(file_path)
    occurences = num_of_appearances(file_path)
    sorted_key = sorted(occurences.items(), key=lambda item: item[1], reverse=True)
    
    occurences = dict(sorted_key)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {number_of_words} total words")
    for key in occurences:
        print(f"{key}: {occurences[key]}")
    print ("============= END ===============")
    
    
main()
