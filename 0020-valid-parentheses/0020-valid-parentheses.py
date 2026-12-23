class Solution:
    def isValid(self, s: str) -> bool:
        last = "       "
        while s:
            s = s.replace("()", "").replace("[]","").replace("{}","")
            if s == last: return False
            last = s

        return True
