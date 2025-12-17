# Task 2: Extending the Prefix Tree Functionality

This implementation extends the base Trie (prefix tree) class with two additional methods:

## Implementation Files

- **`trie.py`**: Base Trie class with standard operations (put, get, contains, delete)
- **`homework.py`**: Extended Homework class that inherits from Trie and implements the required methods
- **`test_homework.py`**: Comprehensive test suite

## Methods Implemented

### 1. `count_words_with_suffix(pattern: str) -> int`

Counts the number of words in the trie that end with the given suffix pattern.

**Features:**
- ✅ Case-sensitive matching
- ✅ Returns 0 if no words match
- ✅ Error handling for invalid inputs (non-string, empty string)
- ✅ Efficient traversal of all words

**Example:**
```python
trie = Homework()
trie.put("apple", 0)
trie.put("application", 1)
trie.count_words_with_suffix("e")  # Returns 1 (apple)
trie.count_words_with_suffix("ion")  # Returns 1 (application)
```

### 2. `has_prefix(prefix: str) -> bool`

Checks if there is at least one word in the trie that starts with the given prefix.

**Features:**
- ✅ Case-sensitive matching
- ✅ Returns True if any word has the prefix
- ✅ Returns False if no words match
- ✅ Error handling for invalid inputs (non-string, empty string)
- ✅ Efficient O(m) time complexity where m is the prefix length

**Example:**
```python
trie = Homework()
trie.put("apple", 0)
trie.put("application", 1)
trie.has_prefix("app")  # Returns True (apple, application)
trie.has_prefix("ban")  # Returns False
```

## Error Handling

Both methods handle incorrect input data:

- **TypeError**: Raised when input is not a string
- **ValueError**: Raised when input is an empty string

```python
trie.count_words_with_suffix(123)  # Raises TypeError
trie.has_prefix("")  # Raises ValueError
```

## Running Tests

Execute the test suite:

```bash
python3 test_homework.py
```

Or run the basic example:

```bash
python3 homework.py
```

## Acceptance Criteria

✅ **1. count_words_with_suffix method** (10 points)
   - Returns the number of words ending in a given pattern
   - Returns 0 if no words match
   - Case-sensitive

✅ **2. has_prefix method** (10 points)
   - Returns True if at least one word has the prefix
   - Returns False if no words match
   - Case-sensitive

✅ **3. Code passes all tests** (10 points)
   - All provided test cases pass
   - Additional comprehensive tests included

✅ **4. Error handling** (10 points)
   - Invalid input data is properly handled
   - Clear error messages

✅ **5. Performance** (10 points)
   - Efficient implementation
   - Works well with large datasets
   - has_prefix: O(m) where m is prefix length
   - count_words_with_suffix: O(n*k) where n is number of words and k is average word length

## Implementation Details

### count_words_with_suffix

This method iterates through all words in the trie using the `_get_all_words` generator and checks each word's ending. While this is O(n) where n is the number of words, it's straightforward and works efficiently for typical use cases.

### has_prefix

This method traverses the trie from the root following the prefix path. It's highly efficient with O(m) complexity where m is the prefix length. Once the prefix node is found, it checks if there are any completions (either the prefix itself is a word, or it has child nodes).

## Time Complexity

- **has_prefix**: O(m) - where m is the length of the prefix
- **count_words_with_suffix**: O(n × k) - where n is the number of words and k is the average word length

## Space Complexity

- Both methods: O(1) - constant extra space (not counting the trie itself)
