class Trie:
    """
    A simple Trie (Prefix Tree) data structure used to store strings
    for efficient prefix-based search.
    """

    def __init__(self):
        # Root node of the trie is an empty dictionary
        self.root = {}

        # Special symbol to mark the end of a word
        self.end_symbol = "*"

    def insert(self, word):
        """
        Inserts a word into the trie.

        Args:
            word (str): The word to insert.
        """
        # TODO: Implement this method

        node = self.root

        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        
        node[self.end_symbol] = word
        


def multi_string_search(big_string, small_strings):
    """
    Determines which strings from small_strings are present in big_string.

    Args:
        big_string (str): The larger string to search within.
        small_strings (List[str]): A list of smaller strings to search for.

    Returns:
        List[bool]: A list of boolean values indicating whether each small string
                    is found in the big string.
    """
    # TODO: Build the trie and search for the small strings
    trie = Trie()
    
    for word in small_strings:
        if word != "":
            trie.insert(word)

    found_strings = {}

    if "" in small_strings:
        found_strings[""] = True

    #Try mathching fron every index in big string
    for i in range(len(big_string)):
        search_from_index(big_string, i, trie, found_strings)

    return [word in found_strings for word in small_strings]




def search_from_index(string, start_index, trie, found_strings):
    """
    Traverses the big string from the given start index, using the trie
    to find matching substrings that correspond to the small strings.

    Args:
        string (str): The big string.
        start_index (int): The index to start searching from.
        trie (Trie): The trie built from the small strings.
        found_strings (dict): A dictionary to record found strings.
    """
    # TODO: Traverse the trie from the start index and record matches
    node = trie.root

    for i in range(start_index, len(string)):
        char = string[i]

        if char not in node:
            break

        node = node[char]

        if trie.end_symbol in node:
            found_strings[node[trie.end_symbol]] = True
