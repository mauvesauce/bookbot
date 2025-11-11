from stats import get_num_words
from stats import character_count
from stats import sort_dict
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

book_path = sys.argv[1]

print("============ BOOKBOT ============")
print(f"Analyzing book found at {book_path}...")
print("----------- Word Count ----------")
print(f"Found {get_num_words(book_path)} total words")
print("--------- Character Count -------")
char_dict = character_count(book_path)
sort_char_dict = sort_dict(char_dict)
for key, value in sort_char_dict:
    print(f"{key}: {value}")
print("============= END ===============")
    

#f"Found {get_num_words('books/frankenstein.txt')} total words")

#print(character_count('books/frankenstein.txt'))