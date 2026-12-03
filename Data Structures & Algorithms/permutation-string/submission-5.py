class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count_s1 = Counter(s1)
        l = 0 
        for i in range(len(s2)):
            if s2[i] in count_s1: 
                while count_s1[s2[i]] == 0:
                    if s2[l] in count_s1:
                        count_s1[s2[l]] += 1
                    l += 1
                count_s1[s2[i]] -= 1
                if sum(count_s1.values()) == 0:
                    return True
            else:
                count_s1 = Counter(s1)
        return False
                    

# s1 = "abc", s2 = "lecaabee"

# a: 1
# b: 1
# c: 1
