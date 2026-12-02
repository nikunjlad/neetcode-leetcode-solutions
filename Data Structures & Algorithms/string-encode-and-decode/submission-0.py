class Solution:

    def encode(self, strs: List[str]) -> str:

        """ 
        1. input string can have any of the valid 256 ASCII characters
        2. Encoding has to be such that delimiter and exact value can be separated
        3. Encoding sends 1 string while decoding refragments it into list of strings
        4. We encode each string with <string_len># prefix and stitch it
        5. Decoding loops over the string. Finds the #. Checks the number before it jumps to 
        next number
        """
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        
        return encoded

    def decode(self, s: str) -> List[str]:
        
        """
        4#neet5#code#
        """
        decoded = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            decoded.append(s[j + 1: j + 1 + length])
            i = j + 1 + length

        return decoded
