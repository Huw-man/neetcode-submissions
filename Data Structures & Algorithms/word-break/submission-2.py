class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {} 
        def check_word(i) -> bool:
            if i in memo:
                return memo[i]
            if i >= len(s):
                return False

            res = any(
                i+len(w) <= len(s) and ((s[i:i+len(w)] == w and i+len(w) == len(s)) or (s[i:i+len(w)] == w and check_word(i+len(w))) ) for w in wordDict
            )
            
            # for w in wordDict:
            #     lw = len(w)
            #     if i+lw > len(s):
            #         continue
            #     # print(s[i:i+lw], w)
            #     if s[i:i+lw] == w:
            #         if i+lw == len(s):
            #             return True
            #         if check_word(i+lw):
            #             return True
            if res:
                return True
            memo[i] = False
            return False
        
        return check_word(0)