def get_num_words(filepath):
    with open(filepath) as f:
        file_content = f.read()
        return len(file_content.split())
    
def character_count(filepath):
    with open(filepath) as f:
        file_content = f.read()
        file_content = file_content.lower()
        file_content = list(file_content)
        chatacter_dict = {}
        charater_set = set()

        for c in file_content:
            if c in charater_set:
                chatacter_dict[c] += 1
            else:
                chatacter_dict[c] = 1
                charater_set.add(c)
        
        return chatacter_dict

def sort_dict(dictionary):
    sorted_list = sorted(dictionary.items(), key=lambda item: item[1], reverse=True)
    sorted_dict = dict(sorted_list)
    return sorted_list