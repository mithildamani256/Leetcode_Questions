class Solution(object):
    def partitionLabels(self, s):
        """
        :type s: str
        :rtype: List[int]
        """

        mapping = {}

        for i in range(len(s)):
            mapping[s[i]] = i
        
        result = []
        chars = 0
        last_index = 0

        for i, char in enumerate(s):
            if last_index < i:
                result.append(chars)
                chars = 0
            index = mapping[char]
            last_index = max(last_index, index)
            chars += 1
        
        result.append(chars)

        return result
        
# s = "eccbbbbdec"
# e -> 8
# c -> 9
# b -> 6
# d -> 7

# 