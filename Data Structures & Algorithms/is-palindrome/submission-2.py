import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        sn=re.sub("[^a-zA-Z0-9]", "", s).lower()
        if "".join(reversed(sn)) == sn:
            return True
        else:
            return False