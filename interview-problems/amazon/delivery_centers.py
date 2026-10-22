# Online-Assessment: Question 1
# Amazon has multiple delivery centers all over the world. A city is given in the form of a grid where the delivery centers are marked as 1 and all other places are marked as 0. Distance between two cells is defined as the maximum absolute distance between x-coordinates and y-coordinates. For example, distance between (x1, y1) and (x2, y2) is max(|x1 - x2|, |y1 - y2|). The inconvenience of the grid is defined as the maximum distance of any place marked 0 from its nearest delivery center.

# Amazon is planning to open a new delivery center to reduce the inconvenience of the grid . Minimize the inconvenience by converting at most one 0 (any place) to 1 (a delivery center) and report this minimum value.

from collections import deque

def getMinimumInconvenience(grid):
    """
    :type grid: List[List[int]]
    :rtype: int
    """
    # Approach: perform bfs from all delivery centers to find the distance to its nearest center, then group each cells row and column bounds by its distance value. Finally, sweep D from maxDist down to 0, growing the bounding box of cells with dist>D. Stop at the first D that fails the check. The last passing D is the answer.
    n, m = len(grid), len(grid[0])
    # create the distance matrix
    dist = [[-1]*m for _ in range(n)]
    q = deque()
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 1:
                dist[i][j] = 0
                q.append((i, j))

    # if we dont have any data center, we place one in the middle of the city - grid
    if not q:
        return max(n//2, m//2)

    # multi-source bfs (8 directions - chebyshev distance)
    while q:
        r, c = q.popleft()
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if 0<=nr<n and 0<=nc<m and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))

    max_d = max(max(row) for row in dist)
    if max_d == 0:
        return 0


    # Bounding box of cells for each exact distance value
    INF = float('inf')
    min_r = [INF] * (max_d + 1)
    max_r = [-INF] * (max_d + 1)
    min_c = [INF] * (max_d + 1)
    max_c = [-INF] * (max_d + 1)
    # Initialize bounding boxes for each distance value, by iterating over the grid and updating the min/max row/column indices for each distance. Physically, this helps in quickly determining the bounding box of cells that are farther than a certain distance D.
    for i in range(n):
        for j in range(m):
            d = dist[i][j]
            min_r[d] = min(min_r[d], i)
            max_r[d] = max(max_r[d], i)
            min_c[d] = min(min_c[d], j)
            max_c[d] = max(max_c[d], j)

    ans = max_d

    # Sweep from max distance down to 0, updating the bounding box of cells with distance greater than D. Stop at the first D that fails the check. The last passing D is the answer. We are essentially trying to find the largest D for which the bounding box of cells with distance greater than D can be covered by a new delivery center within distance D.
    lo_r, hi_r, lo_c, hi_c = INF, -INF, INF, -INF
    for D in range(max_d-1, -1, -1):
        # print(D)
        lo_r = min(lo_r, min_r[D+1])
        hi_r = max(hi_r, max_r[D+1])
        lo_c = min(lo_c, min_c[D+1])
        hi_c = max(hi_c, max_c[D+1])
        dist_r = (hi_r-lo_r+1)//2
        dist_c = (hi_c-lo_c+1)//2
        if dist_r <=D and dist_c <=D:
            ans = D
        else:
            break
    return ans


# examples
grid = [
    [0, 1, 0],
    [0, 0, 0],
    [1, 0, 0]
]
print(getMinimumInconvenience(grid)) # Expected output: 1
grid = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0]
]
print(getMinimumInconvenience(grid)) # Expected output: 1

# hard example
grid = [
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [1, 0, 0, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0]
]
print(getMinimumInconvenience(grid)) # Expected output: 2
