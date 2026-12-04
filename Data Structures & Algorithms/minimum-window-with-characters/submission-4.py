from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_counts = Counter(t)
        s_counts = Counter(s)

        # check the counter of s are at least in t
        if any(s_counts[letter] < count for letter, count in t_counts.items()):
            return ""
        
        
        window = Counter()
        l = 0
        best_length = len(s) +1
        best_start = l
        required = len(t_counts)
        satisfied = 0

        for r, s_char in enumerate(s):
            window[s_char] += 1
            if window[s_char] == t_counts[s_char]:
                satisfied += 1

            while satisfied == required:
                length = r-l+1
                if length < best_length:
                    best_start = l
                    best_length = length

                if s[l] in t_counts:
                    if window[s[l]] == t_counts[s[l]]:
                        satisfied -= 1
                window[s[l]] -=1
                l += 1

        return s[best_start:best_start+best_length]

        