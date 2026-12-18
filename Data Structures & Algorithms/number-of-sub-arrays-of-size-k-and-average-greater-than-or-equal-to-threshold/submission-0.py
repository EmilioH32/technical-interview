class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        start, state, res = 0, 0, 0 
        for end in range(len(arr)):
            state += arr[end]
            if end - start + 1 == k:
                if state / k >= threshold:
                    res += 1
                state -= arr[start]
                start += 1
        return res