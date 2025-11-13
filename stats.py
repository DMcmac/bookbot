def word_count(text):
    words = text.split()
    count = len(words)
    return count

def symbol_counter(text):
    lowercase_text = text.lower()
    char_count = {}
    for c in lowercase_text:
        if c in char_count:
            char_count[c] += 1
        else:
            char_count[c] = 1
    return char_count

def sorted_results(char_dict):
    results = []
    for key, value in char_dict.items():
        results.append({"char" : key, "num" : value})

    def sort_on(n):
        return n["num"]
    
    results.sort(key=sort_on, reverse=True)
    return results

