class Solution:
    # check if all letters in cand are in base
    def string_contained(self, cand: str, base: str):
        base = [let for let in base]
        for let in cand:
            if let in base:
                base.remove(let)
            else:
                return False
        return True

    
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # We need to see if there is a window of length
        # len(s1) such that this window contains all 
        # letters of s1

        # We can use a constant length sliding window to
        # pass through all possible segments of s2 in O(n)
        # time

        start = 0 # inclusive start
        end = len(s1) # exclusive end

        # a permutation cannot be in s2 if s1 is shorter 
        # than s1, so we return if so
        if len(s2) < len(s1):
            return False

        while end <= len(s2):
            # check if s2[start:end] is a permutation
            # If segment is contained, it is included, so 
            # we return True
            contained = self.string_contained(s2[start:end], s1)
            if contained:
                return True

            start += 1
            end += 1

        return False
        