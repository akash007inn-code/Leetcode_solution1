class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        count = 0
        buckets = set()
        for i in range(len(hamsters)):
            if hamsters[i] == 'H':
                if i - 1 in buckets or i + 1 in buckets:
                    continue
                if i + 1 < len(hamsters) and hamsters[i + 1] == '.':
                    buckets.add(i + 1)
                    count += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets.add(i - 1)
                    count += 1
                else:
                    return -1
        return count