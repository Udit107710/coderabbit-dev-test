def is_palindrome(s):
    """Check if a string is a palindrome using slicing."""
    return s == s[::-1]

def partition(s: str) -> list[list[str]]:
    """
    Find all possible palindrome partitions of a string.
    """
    result = []
    current_partition = []
    n = len(s)

    def backtrack(start_index):
        """
        Recursive helper function to find partitions using backtracking.
        """
        # Base case: If we have reached the end of the string, add the
        # current partition to the result list.
        if start_index == n:
            result.append(current_partition[:]) # Append a copy
            return

        # Explore all possible end positions for the current substring
        for end_index in range(start_index+1, n):
            substring = s[start_index:end_index + 1]
            if is_palindrome(substring):
                # If the substring is a palindrome, add it to the current partition
                current_partition.append(substring)
                # Recurse for the remaining part of the string
                backtrack(end_index + 1)
                # Backtrack: remove the last added substring to explore other possibilities
                current_partition.pop()

    backtrack(0)
    return result

# Example Usage:
s1 = "aab"
print(f"Input: '{s1}'")
print(f"Partitions: {partition(s1)}")
# Example 2:
s2 = "racecar"
print(f"\nInput: '{s2}'")
print(f"Partitions: {partition(s2)}")
