class Solution:
    def isPalindrome(self, s: str) -> bool:
        news = []

        for ch in s:
            if ch.isalnum():
                news.append(ch.lower())

        left, right = 0, len(news) - 1

        while left < right:
            if news[left] != news[right]:
                return False
            left += 1
            right -= 1

        return True