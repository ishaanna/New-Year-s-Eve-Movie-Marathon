# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from data import CHART, EVENTS, SHOWS
CHART = [
    "XXOOXOOOX",   # row 1 (closest to the screen)
    "OOOXXOOOO",   # row 2
    "XOOOOXXOO",   # row 3
    "OOXXOOOOO",   # row 4
    "XXXOOOXXX",   # row 5 (back row)
]

# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    seats = []
    for r_idx, row in enumerate(chart):
        for s_idx, seat in enumerate(row):
            if seat == 'O':
                seats.append((r_idx, s_idx))
    return seats


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []
    for r, row in enumerate(chart, start=1):
        for s in range(1,len(row) - size + 2):
            if row[s -1:s - 1 + size] == 'O' * size:
                spots.append([(r, s +i) for i in range(size)])
    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spots(chart, size):
    mid_row = (len(chart) + 1) / 2
    spots = []
    for r, row in enumerate(chart, start=1):
        mid_seat = (len(row) + 1) / 2
        for s in range(1, len(row) - size + 2):
            if row[s - 1:s - 1 + size] != '0' * size:
                continue
            left_empty = (s == 1) or (row[s - 2] == 'O')
            right_empty = (s + size - 1 == len(row)) or (row[s - 1 + size] == 'O')
            if left_empty and right_empty:
                group_mid = s + (size - 1) / 2
                dist = abs(r - mid_row) + abs(group_mid - mid_seat)
                spots.append(((r, s), dist))
    return spots

def best_spot(chart, size):
    spots = valid_spots(chart,size)
    if not spots:
        return None
    best, _ = min(spots, key=lambda item: (item[1], -item[0][0], item[0][1]))
    return best

# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    grid = [list(row) for row in chart]
    seated = {}
    sizes = {}
    waitlist = []
def try_seat(name, size):
    spot = best_spot(["".join(row) for row in grid], size)
    if spot is None:
        return False
    r, s = spot
    for i in range(size):
        grid[r - 1][s - 1 + i] = 'X'
        seated[name] = spot
        return True

    for event in events:
        if event[0] == 'book':
            _,name = event
            size[name] = size
            if not try_seat(name, size):
                waitlist.append(name)
        
        elif event[0] == 'cancel':
            _, name = event
            if name in seated:
                r, s = seated.pop(name)
                size = sizes.pop(name)
                for i in range(size):
                    grid[r - 1][s - 1 + i] = '.'

                still_waiting = []
                for w_name in waitlist:
                    if not try_seat(w_name, sizes[w_name]):
                        still_waiting.append(w_name)
                waitlist = still_waitlsting
            elif name in waitlist:
                waitlist.remove(name)
                sizes.pop(name, None)

        final_chart = ["".join(row) for row in grid]
        return (final_chart, seated, waitlist)
                



# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    if not shows:
        return []

    first_spots = valid_spots(shows[0][1], size)
    if not first_spots:
        return None

    # dp maps spot (r,s) -> (min_moves, min_total_dist, path)
    dp = {spots: (0, dist,[spots]) for spot, dist, in first_spots}

    for _, chart in shows [1:]:
        curr_spots = valid_spots(chart, size)
        if not curr_spots:
            return None

        next_dp = {}
        for curr_spot, dist in curr_spots:
            best_choice = None
            for prev_spot, (prev_moves, prev_dist, prev_path) in dp.items():
                moves = prev_moves + (0 if prev_spot == curr_spot else 1)
                total_dist = prev_dist + dist
                candidate = (moves, total_dist, prev_path + [curr_spots])

            if best_choice is None or candidate[:2] < best_choice[:2]:
                best_choice = candidate

            next_dp[curr_spot] = best_choice

        dp = next_dp

    best_overall = min(dp.values(), key=lambda x: (x[0], x[1]))
    return best_overall[2]


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
