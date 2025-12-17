from trie import Trie


class Homework(Trie):
    """Extended Trie with suffix counting and prefix checking capabilities."""
    
    def count_words_with_suffix(self, pattern: str) -> int:
        """
        Count the number of words ending with a given pattern (suffix).
        
        Args:
            pattern: The suffix pattern to search for
            
        Returns:
            The number of words ending with the pattern
            
        Raises:
            TypeError: If pattern is not a string
            ValueError: If pattern is an empty string
        """
        # Validate input
        if not isinstance(pattern, str):
            raise TypeError("Pattern must be a string")
        
        if not pattern:
            raise ValueError("Pattern cannot be empty")
        
        # Count words with the suffix
        count = 0
        for word in self._get_all_words():
            if word.endswith(pattern):
                count += 1
        
        return count
    
    def has_prefix(self, prefix: str) -> bool:
        """
        Check if there is at least one word with the given prefix.
        
        Args:
            prefix: The prefix to search for
            
        Returns:
            True if at least one word with the prefix exists, False otherwise
            
        Raises:
            TypeError: If prefix is not a string
            ValueError: If prefix is an empty string
        """
        # Validate input
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")
        
        if not prefix:
            raise ValueError("Prefix cannot be empty")
        
        # Traverse the trie to find the prefix
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        
        # Check if there are any words with this prefix
        # Either the prefix itself is a word, or it has children (continuations)
        return node.is_end_of_word or len(node.children) > 0


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Check the number of words ending with a given suffix
    print("Testing count_words_with_suffix:")
    print(f"Words ending with 'e': {trie.count_words_with_suffix('e')}")  # 1 (apple)
    assert trie.count_words_with_suffix("e") == 1  # apple
    print(f"Words ending with 'ion': {trie.count_words_with_suffix('ion')}")  # 1 (application)
    assert trie.count_words_with_suffix("ion") == 1  # application
    print(f"Words ending with 'a': {trie.count_words_with_suffix('a')}")  # 1 (banana)
    assert trie.count_words_with_suffix("a") == 1  # banana
    print(f"Words ending with 'at': {trie.count_words_with_suffix('at')}")  # 1 (cat)
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Check the presence of a prefix
    print("\nTesting has_prefix:")
    print(f"Has prefix 'app': {trie.has_prefix('app')}")  # True (apple, application)
    assert trie.has_prefix("app") == True  # apple, application
    print(f"Has prefix 'bat': {trie.has_prefix('bat')}")  # False
    assert trie.has_prefix("bat") == False
    print(f"Has prefix 'ban': {trie.has_prefix('ban')}")  # True (banana)
    assert trie.has_prefix("ban") == True  # banana
    print(f"Has prefix 'ca': {trie.has_prefix('ca')}")  # True (cat)
    assert trie.has_prefix("ca") == True  # cat

    print("\n✅ All tests passed!")
    
    # Additional tests for error handling
    print("\nTesting error handling:")
    try:
        trie.count_words_with_suffix(123)
        print("❌ Should have raised TypeError")
    except TypeError as e:
        print(f"✅ Caught expected TypeError: {e}")
    
    try:
        trie.has_prefix(None)
        print("❌ Should have raised TypeError")
    except TypeError as e:
        print(f"✅ Caught expected TypeError: {e}")
    
    try:
        trie.count_words_with_suffix("")
        print("❌ Should have raised ValueError")
    except ValueError as e:
        print(f"✅ Caught expected ValueError: {e}")
    
    try:
        trie.has_prefix("")
        print("❌ Should have raised ValueError")
    except ValueError as e:
        print(f"✅ Caught expected ValueError: {e}")
    
    print("\n✅ All error handling tests passed!")
