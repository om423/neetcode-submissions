class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        arr = list(zip(timestamp, username, website))
        arr.sort()

        usermap = defaultdict(list)
        for t, u, w in arr:
            usermap[u].append(w)
        count = defaultdict(int)
        for user in usermap:
            patterns = set()

            for i in range(len(usermap[user])):
                for j in range(i + 1, len(usermap[user])):
                    for k in range(j + 1, len(usermap[user])):
                        patterns.add((usermap[user][i], usermap[user][j], usermap[user][k]))

            for pattern in patterns:
                count[pattern] += 1
        res = tuple()
        max = 0
        for pattern in count:
            if count[pattern] > max or (count[pattern] == max and pattern < res):
                max = count[pattern]
                res = pattern
        return list(res)