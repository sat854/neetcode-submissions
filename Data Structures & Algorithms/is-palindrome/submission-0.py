class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = s.lower()
        s_i = []
        s_j = []
        for i in range(len(s1)):
            if s1[i].isalnum():
                s_i.append(s1[i])
        for j in range(len(s1)-1, -1, -1):
            if s1[j].isalnum():
                s_j.append(s1[j])
        if s_i == s_j:
            return True
        else:
            return False


