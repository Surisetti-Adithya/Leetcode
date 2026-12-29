class Solution:
    def containsNearbyDuplicate(self, a: list[int], k: int) -> bool:
        s = set()
        for i in range(len(a)):
            if a[i] in s:
                return True
            s.add(a[i])
            if len(s)>k:
                s.remove(a[i-k])
        return False