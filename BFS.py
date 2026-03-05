from collections import deque

class State:
    def __init__(self, m, c, boat, path):
        self.m = m
        self.c = c
        self.boat = boat
        self.path = path

    def is_valid(self):
        if self.m < 0 or self.c < 0 or self.m > 3 or self.c > 3:
            return False
        if self.m > 0 and self.m < self.c:
            return False
        if (3 - self.m) > 0 and (3 - self.m) < (3 - self.c):
            return False
        return True

    def is_goal(self):
        return self.m == 0 and self.c == 0 and self.boat == 0

    def __hash__(self):
        return hash((self.m, self.c, self.boat))

    def __eq__(self, other):
        return self.m == other.m and self.c == other.c and self.boat == other.boat

def get_next_states(curr):
    next_states = []
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    for dm, dc in moves:
        if curr.boat == 1:
            new_state = State(curr.m - dm, curr.c - dc, 0, curr.path + [(curr.m, curr.c, curr.boat)])
        else:
            new_state = State(curr.m + dm, curr.c + dc, 1, curr.path + [(curr.m, curr.c, curr.boat)])
        if new_state.is_valid():
            next_states.append(new_state)
    return next_states

def solve_bfs():
    initial = State(3, 3, 1, [])
    queue = deque([initial])
    visited = {initial}
    while queue:
        curr = queue.popleft()
        if curr.is_goal():
            return curr.path + [(0, 0, 0)]
        for next_s in get_next_states(curr):
            if next_s not in visited:
                visited.add(next_s)
                queue.append(next_s)
    return None

solution = solve_bfs()
if solution:
    print("M  C  BoatSide(1=Left, 0=Right)")
    for s in solution: print(f"{s[0]}  {s[1]}  {s[2]}")