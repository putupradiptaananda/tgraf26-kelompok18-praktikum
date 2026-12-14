# using Warnsdorff's heuristic with random tie-breaking and restarts

BOARD_SIZE = 8
DIRECTION_AMOUNT = 8
import heapq
import random
import time

# knight movement
DIRECTIONS = [
    [2, 1], [1, 2], [-1, 2], [-2, 1], [-2, -1], [-1, -2], [1, -2], [2, -1]
]


def KnightMoves_nextnext_count(curr_x, curr_y, board, directions):
    count = 0
    n = len(board)

    for i in range(DIRECTION_AMOUNT):
        next_x = curr_x + directions[i][0]
        next_y = curr_y + directions[i][1]

        if (0 <= next_x < n and 0 <= next_y < n and board[next_x][next_y] == -1):
            count += 1

    return count


def KnightMoves_next(curr_x, curr_y, board, directions):
    moveList = []
    n = len(board)

    for i in range(DIRECTION_AMOUNT):
        next_x = curr_x + directions[i][0]
        next_y = curr_y + directions[i][1]

        # loop through possible moves
        if (0 <= next_x < n and 0 <= next_y < n and board[next_x][next_y] == -1):

            # Warnsdorff: prefer the move with the fewest onward moves.
            # The random tie-breaker makes each attempt different, so a
            # dead end can be escaped by simply retrying instead of
            # backtracking through the whole search tree.
            # is the only differences between builds
            options = KnightMoves_nextnext_count(next_x, next_y, board, directions)
            heapq.heappush(moveList, [options, random.random(), i])

    return moveList


def _is_knight_move(x1, y1, x2, y2):
    dx = abs(x1 - x2)
    dy = abs(y1 - y2)
    return (dx, dy) in ((1, 2), (2, 1))


def _build_tour(start_x, start_y, is_closed):
    """Try to build one tour with randomized Warnsdorff.

    Returns the board (matrix of visit order) or None when this attempt
    runs into a dead end. It never recurses and never backtracks.
    """
    board = [[-1] * BOARD_SIZE for _ in range(BOARD_SIZE)]
    board[start_x][start_y] = 0

    curr_x, curr_y = start_x, start_y

    for step in range(1, BOARD_SIZE * BOARD_SIZE):
        moves = KnightMoves_next(curr_x, curr_y, board, DIRECTIONS)
        if not moves:
            return None

        # Lowest onward-count wins; random values break ties.
        _, _, direction_index = heapq.heappop(moves)
        curr_x += DIRECTIONS[direction_index][0]
        curr_y += DIRECTIONS[direction_index][1]
        board[curr_x][curr_y] = step

    if is_closed and not _is_knight_move(curr_x, curr_y, start_x, start_y):
        return None

    return board


def KTSolver(start_x, start_y, is_closed=False, max_attempts=50000, time_limit=5.0):
    """Find a knight's tour from (start_x, start_y).

    Uses repeated randomized Warnsdorff attempts. Not recursive
    """
    if not (0 <= start_x < BOARD_SIZE and 0 <= start_y < BOARD_SIZE):
        return []

    deadline = time.time() + time_limit

    for _ in range(max_attempts):
        board = _build_tour(start_x, start_y, is_closed)
        if board is not None:
            return board

        # Safety valve: give up cleanly instead of running forever.
        if time.time() > deadline:
            break

    return []


def initKT(start_x, start_y, is_closed=False):
    return KTSolver(start_x, start_y, is_closed)
