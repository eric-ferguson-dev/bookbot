import sys
from stats import txt_word_count, char_count, char_sort, char_print

def get_book_text(filepath):
    """Opens a book file and returns its content as a string."""
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

# def txt_word_count(text):
#     return len(text.split())

def main():
    """Calls get_book_text and prints the results to the console."""
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1] # "books/frankenstein.txt"
    text = get_book_text(book_path)
    word_count = txt_word_count(text)
    character_count = char_count(text)
    character_sort = char_sort(character_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    char_print(character_sort)
    print("============= END ===============")

main()
