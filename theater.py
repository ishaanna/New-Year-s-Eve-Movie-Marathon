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
            if seat == '0':
                seats.append((r_idx, s_idx))
    return seats


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []
    for r, row in enumerate(chart, start=1):
        for s in range(1,len(row) - size + 2):
            if row[s -1:s - 1 + size] == '0' * size:
                spots.append([(r, s +i) for i in range(size)])
    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    mid_row = (len(chart) + 1) / 2
    spots = []
    for r, row in enumeraate(chart, start=1):
        mid_seat = (len(row) + 1) / 2
        for s in range(1, len(row) - size + 2):
            if row[s - 1:s - 1 + size] != '0' * size:
                continue
            left_empty = (s == 1) or (row[s - 2] == '0')
            right_empty = (s + size - 1 == len(row)) or (row[s - 1 + size] == '0')
            if left_empty and right_empty:
                group_mid = s + (size - 1) / 2
                dist = abs(r - mid_row) + abs(group_mid - mid_seat)
                sports.append(((r, s), dist))
    return spots

def best_spot(chart, size):
    spots = valid_spots(chart,size)
    if not spots:
        return None
    best, _ = min(spots, key=lambda item: (iten[1], -item[0][0], item[0][1]))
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
        elif name in waitlist
        waitlist.remove(name)
        sizes.pop(name, None)

final_chart = ["".join(row) for row in grid]
return (final_chart, seated, waitlist)
                



# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
