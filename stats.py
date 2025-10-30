def get_num_words(path):
    file_contents = ''
    with open(path) as f:
        file_contents = f.read()
    nums = len(file_contents.split())
    return nums



def num_of_appearances(path):
    file_contents = ''
    with open(path) as f:
        file_contents = f.read()
    occurences = {}
    for char in file_contents:
        char_lower = char.lower()
        if char_lower not in occurences:
            occurences[char_lower] = 1
        else:
            occurences[char_lower] += 1
    return occurences
        


