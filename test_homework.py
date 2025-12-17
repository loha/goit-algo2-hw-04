#!/usr/bin/env python3
"""Test script for the Homework Trie implementation."""

from homework import Homework


def test_basic_functionality():
    """Test basic count_words_with_suffix and has_prefix functionality."""
    print("=" * 60)
    print("Testing basic functionality...")
    print("=" * 60)
    
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)
    
    # Test count_words_with_suffix
    print("\n1. Testing count_words_with_suffix:")
    tests = [
        ("e", 1, "apple"),
        ("ion", 1, "application"),
        ("a", 1, "banana"),
        ("at", 1, "cat"),
        ("xyz", 0, "no matches"),
    ]
    
    for suffix, expected, desc in tests:
        result = trie.count_words_with_suffix(suffix)
        status = "✅" if result == expected else "❌"
        print(f"   {status} Suffix '{suffix}': {result} (expected {expected}) - {desc}")
        assert result == expected, f"Failed for suffix '{suffix}'"
    
    # Test has_prefix
    print("\n2. Testing has_prefix:")
    prefix_tests = [
        ("app", True, "apple, application"),
        ("bat", False, "no matches"),
        ("ban", True, "banana"),
        ("ca", True, "cat"),
        ("apple", True, "exact match"),
        ("xyz", False, "no matches"),
    ]
    
    for prefix, expected, desc in prefix_tests:
        result = trie.has_prefix(prefix)
        status = "✅" if result == expected else "❌"
        print(f"   {status} Prefix '{prefix}': {result} (expected {expected}) - {desc}")
        assert result == expected, f"Failed for prefix '{prefix}'"
    
    print("\n✅ All basic functionality tests passed!")


def test_error_handling():
    """Test error handling for invalid inputs."""
    print("\n" + "=" * 60)
    print("Testing error handling...")
    print("=" * 60)
    
    trie = Homework()
    trie.put("test", 0)
    
    # Test count_words_with_suffix errors
    print("\n1. Testing count_words_with_suffix error handling:")
    
    # TypeError for non-string
    try:
        trie.count_words_with_suffix(123)
        print("   ❌ Should have raised TypeError for integer input")
        assert False
    except TypeError as e:
        print(f"   ✅ Caught expected TypeError: {e}")
    
    # ValueError for empty string
    try:
        trie.count_words_with_suffix("")
        print("   ❌ Should have raised ValueError for empty string")
        assert False
    except ValueError as e:
        print(f"   ✅ Caught expected ValueError: {e}")
    
    # Test has_prefix errors
    print("\n2. Testing has_prefix error handling:")
    
    # TypeError for None
    try:
        trie.has_prefix(None)
        print("   ❌ Should have raised TypeError for None input")
        assert False
    except TypeError as e:
        print(f"   ✅ Caught expected TypeError: {e}")
    
    # ValueError for empty string
    try:
        trie.has_prefix("")
        print("   ❌ Should have raised ValueError for empty string")
        assert False
    except ValueError as e:
        print(f"   ✅ Caught expected ValueError: {e}")
    
    print("\n✅ All error handling tests passed!")


def test_case_sensitivity():
    """Test that methods are case-sensitive."""
    print("\n" + "=" * 60)
    print("Testing case sensitivity...")
    print("=" * 60)
    
    trie = Homework()
    trie.put("Apple", 0)
    trie.put("application", 1)
    
    # Test suffix case sensitivity
    print("\n1. Testing suffix case sensitivity:")
    assert trie.count_words_with_suffix("e") == 1, "Should match 'Apple' only"
    print("   ✅ Lowercase suffix 'e' matches only 'Apple'")
    
    assert trie.count_words_with_suffix("ion") == 1, "Should match 'application' only"
    print("   ✅ Suffix 'ion' matches only 'application'")
    
    # Test prefix case sensitivity
    print("\n2. Testing prefix case sensitivity:")
    assert trie.has_prefix("app") == True, "Should find 'application'"
    print("   ✅ Lowercase prefix 'app' finds 'application'")
    
    assert trie.has_prefix("App") == True, "Should find 'Apple'"
    print("   ✅ Uppercase prefix 'App' finds 'Apple'")
    
    assert trie.has_prefix("xyz") == False, "Should not find anything"
    print("   ✅ Prefix 'xyz' doesn't find matches")
    
    print("\n✅ All case sensitivity tests passed!")


def test_large_dataset():
    """Test performance on a larger dataset."""
    print("\n" + "=" * 60)
    print("Testing with larger dataset...")
    print("=" * 60)
    
    import time
    
    trie = Homework()
    
    # Generate test data
    test_words = []
    for i in range(1000):
        test_words.append(f"word{i}")
        test_words.append(f"test{i}")
        test_words.append(f"data{i}suffix")
    
    # Insert words
    start = time.time()
    for i, word in enumerate(test_words):
        trie.put(word, i)
    insert_time = time.time() - start
    print(f"\n   Inserted {len(test_words)} words in {insert_time:.4f}s")
    
    # Test suffix search
    start = time.time()
    count = trie.count_words_with_suffix("suffix")
    suffix_time = time.time() - start
    print(f"   ✅ Found {count} words with suffix 'suffix' in {suffix_time:.4f}s")
    assert count == 1000
    
    # Test prefix search
    start = time.time()
    has_word = trie.has_prefix("word")
    prefix_time = time.time() - start
    print(f"   ✅ Prefix search for 'word' returned {has_word} in {prefix_time:.4f}s")
    assert has_word == True
    
    start = time.time()
    has_xyz = trie.has_prefix("xyz")
    prefix_time2 = time.time() - start
    print(f"   ✅ Prefix search for 'xyz' returned {has_xyz} in {prefix_time2:.4f}s")
    assert has_xyz == False
    
    print("\n✅ All large dataset tests passed!")


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("HOMEWORK TRIE IMPLEMENTATION - TEST SUITE")
    print("=" * 60)
    
    try:
        test_basic_functionality()
        test_error_handling()
        test_case_sensitivity()
        test_large_dataset()
        
        print("\n" + "=" * 60)
        print("🎉 ALL TESTS PASSED SUCCESSFULLY! 🎉")
        print("=" * 60)
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        return 1
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
