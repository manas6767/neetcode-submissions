class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in range(len(strs)):
            count = len(strs[i])
            encoded_string = encoded_string + str(count) + '#' + strs[i]
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        while s:
            j = 0
            while s[j] != '#':
                j += 1
            start = j + 1
            count = int(s[:j])
            end = start + count
            string_to_add = str(s[start:end])
            decoded_strs.append(string_to_add)
            s = s[end:]
        return decoded_strs

