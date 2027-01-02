class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen={}
        max_length=0
        l=0
        r=0
        n=len(s)
        count=0
        #dvdf "zxyzxyz" "pwwkew""
        while r<n:

            if s[r] in seen:
                for x in range(l,seen[s[r]]):
                    del seen[s[x]]
                    count-=1
                l=seen[s[r]]+1 # while bringing it to here, we have to forget all the occurrences happened till there?
                seen[s[r]] = r
            else:
                count+=1
                seen[s[r]] = r
                max_length = max(max_length, count)

            
            # increment r always
            r+=1

        return max_length