def txt_word_count(text):
    return len(text.split())

def char_count(text):
    char_counts = {}
    for char in text.lower():
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts

def sort_on(characters):
    return characters["num"]

def char_sort(chr_count):
    char_list = []
    for char, count in chr_count.items():
        char_list.append({"char": char, "num": count})
    char_list.sort(reverse=True, key=sort_on)
    return char_list

def char_print(char_list):
    for item in char_list:
        # skip non-letters
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")