from collections import Counter, defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # We need to create keys for each word which will be same as for other anagram words
        # each letter can be represented as a position on 1-26 characters alphabetic hashset key
        # each letters' frequency will be added to the letters position
        anagrams = defaultdict(list)
        for word in strs:
            keylist = [0]*26 # list of 26 zeroes where we will write the frequencies
            letters = Counter(word) # word and its letter frequencies
            # write it onto the keylist
            # map letter to position {a:2, b:3}
            for letter in letters:
                pos = ord(letter)-ord("a") # first position is a. zero is first position. a will return 0.
                keylist[pos]+=letters[letter] # at the correct position, increment the frequency by 1
            final_key = tuple(keylist)
            anagrams[final_key].append(word)
        result = []
        for value in anagrams.values():
            result.append(value)
        return result

            




