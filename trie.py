class TrieNode:
    """Node in the Trie structure."""
    
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.value = None


class Trie:
    """Basic Trie (prefix tree) implementation."""
    
    def __init__(self):
        self.root = TrieNode()
    
    def put(self, key: str, value) -> None:
        """
        Insert a key-value pair into the trie.
        
        Args:
            key: The string key to insert
            value: The value associated with the key
        """
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        
        node = self.root
        for char in key:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        
        node.is_end_of_word = True
        node.value = value
    
    def get(self, key: str):
        """
        Get the value associated with a key.
        
        Args:
            key: The string key to search for
            
        Returns:
            The value associated with the key, or None if not found
        """
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        
        node = self.root
        for char in key:
            if char not in node.children:
                return None
            node = node.children[char]
        
        return node.value if node.is_end_of_word else None
    
    def contains(self, key: str) -> bool:
        """
        Check if a key exists in the trie.
        
        Args:
            key: The string key to search for
            
        Returns:
            True if the key exists, False otherwise
        """
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        
        node = self.root
        for char in key:
            if char not in node.children:
                return False
            node = node.children[char]
        
        return node.is_end_of_word
    
    def delete(self, key: str) -> bool:
        """
        Delete a key from the trie.
        
        Args:
            key: The string key to delete
            
        Returns:
            True if the key was deleted, False if it didn't exist
        """
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        
        def _delete(node, key, depth):
            if depth == len(key):
                if not node.is_end_of_word:
                    return False
                node.is_end_of_word = False
                node.value = None
                return len(node.children) == 0
            
            char = key[depth]
            if char not in node.children:
                return False
            
            should_delete_child = _delete(node.children[char], key, depth + 1)
            
            if should_delete_child:
                del node.children[char]
                return len(node.children) == 0 and not node.is_end_of_word
            
            return False
        
        return _delete(self.root, key, 0)
    
    def _get_all_words(self, node=None, prefix=""):
        """
        Helper method to get all words in the trie.
        
        Args:
            node: Current node (defaults to root)
            prefix: Current prefix string
            
        Yields:
            All complete words in the trie
        """
        if node is None:
            node = self.root
        
        if node.is_end_of_word:
            yield prefix
        
        for char, child_node in node.children.items():
            yield from self._get_all_words(child_node, prefix + char)
