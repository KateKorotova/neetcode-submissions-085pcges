class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        freq_s1 = defaultdict(int)
        freq_window = defaultdict(int)
        window_l = len(s1)

        for i in range(window_l):
            freq_s1[s1[i]] += 1
            freq_window[s2[i]] += 1
        
        for i in range(len(s2) - window_l):
            if freq_s1 == freq_window:
                return True
            if freq_window[s2[i]] > 1:
                freq_window[s2[i]] -= 1
            else:
                del freq_window[s2[i]]
            freq_window[s2[i+window_l]] += 1
        return freq_s1 == freq_window
