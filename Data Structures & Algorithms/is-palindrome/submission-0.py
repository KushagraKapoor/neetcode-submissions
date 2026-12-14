class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Filter only alphanumeric characters and convert to lowercase
        filtered_chars = [char.lower() for char in s if char.isalnum()]

        # Initialize pointers for the start and end of the filtered list
        i, j = 0, len(filtered_chars) - 1

        # Use two-pointer technique to check for palindrome
        while i < j:
            if filtered_chars[i] != filtered_chars[j]:
                return False
            i += 1
            j -= 1

        return True
