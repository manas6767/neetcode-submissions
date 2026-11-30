class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in range(len(strs)):
            encoded_string += strs[i]
            encoded_string += '😭'
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        string_to_add = ""
        for i in range(len(s)):
            string_to_add += s[i]
            if string_to_add[-1] == '😭':
                string_to_add = string_to_add[:-1]
                decoded_strs.append(string_to_add)
                string_to_add = ""
        return decoded_strs
