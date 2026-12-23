"""limit.py - a simple per-source limit, for server code."""
from collections import defaultdict, deque

class Limit:
    def __init__(self, most=5, window=60):
        self.most, self.window, self.seen = most, window, defaultdict(deque)

    def allow(self, source, now):
        q = self.seen[source]
        while q and now - q[0] >= self.window:
            q.popleft()
        if len(q) >= self.most:
            return False
        q.append(now)
        return True
