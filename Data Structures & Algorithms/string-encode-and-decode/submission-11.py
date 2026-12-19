class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        result= []
        for word in strs:
            n = len(word)
            encw = str(n)+"#"+word
            result.append(encw)
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        n = len(s)
        i=0
        result = []
        while i < n: # free range movement of pointer so we can jump to next word
            #"1#a"
            # loop must always start with strings length
            # 
            length = ""
            j=i
            while s[j] != "#":
                length = length+str(s[j]) # find length in case multi digit length
                j+=1 # increment loop counter
            nlength = int(length)
            # lets say we got 1 as length for 1#a. so for j=0, length=1, j=1 loop breaks at #, which is at j
            # so word starts from 2, that is j+1, till the length incrementing by 1
            word = s[j+1:j+1+nlength]
            result.append(word)
            i=j+1+nlength #increment it to next word
        return result


