class Solution:
    def reorganizeString(self, s: str) -> str:
        maxHeap = []
        count = Counter(s)
        for char, cnt in count.items():
            maxHeap.append([-cnt, char])

        prev = None
        res = ""
        while maxHeap or prev:
            if prev and not maxHeap:
                return ""

            cnt, char = heapq.heappop(maxHeap)
            cnt += 1
            res += char
            if prev:
                heapq.heappush(maxHeap, prev)
                prev = None
            if cnt != 0:
                prev = [cnt, char]
        return res