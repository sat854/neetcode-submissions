class Solution:

    def encode(self, strs: List[str]) -> str:
        final = ""
        for n in strs:
            final += str(len(n))+"#"+n
        return final

    def decode(self, s: str) -> List[str]:
        temp = []
        i = 0
        while i < len(s):
            j = s.find("#", i)
            length = int(s[i:j])
            word = s[j+1 : j+1+length]
            temp.append(word)
            i = j+1+length
        return temp




