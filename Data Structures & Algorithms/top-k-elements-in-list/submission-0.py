class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        buckets = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            count[n] += 1
        out = []
        for c in count:
            buckets[count[c]].append(c)
        for i in range(len(buckets) - 1, 0, -1):
            for elem in buckets[i]:
                out.append(elem)
                if len(out) == k:
                    return out
            
                