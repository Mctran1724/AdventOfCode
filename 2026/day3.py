import math

import aocd

def day3():
    grid = aocd.get_data(day=3, year=2026).split("\n")
    # grid = ["#"*5 for _ in range(5)]
    tree_locations = set()
    m: int = len(grid)
    n: int = len(grid[0])

    for i in range(m):
        for j in range(n):
            if grid[i][j] == "#":
                tree_locations.add((i, j))

    def part1():
        num_squares = 0
        # Assume each spot is a top left corner
        for r, c in tree_locations:
            # Check all positions this could be the topleft-most corner of
            remaining_rows = m - r
            remaining_cols = n - c

            for side_length in range(1, min(remaining_rows, remaining_cols)):
                top_right = (r, c+side_length)
                bottom_left = (r+side_length, c)
                bottom_right = (r+side_length, c+side_length)


                num_squares += 1 if (top_right in tree_locations) and (bottom_left in tree_locations) and (bottom_right in tree_locations) else 0
        return num_squares

    def part2():
        # Treat every pair of points as a potential diagonal. Look for the other squares, then use inclusion exclusion since we recounted the same square twice for each diagonal
        seen_squares = 0

        for x1, y1 in tree_locations:
            for x2, y2 in tree_locations:
                if x1==x2 and y1==y2:
                    continue
                # Otherwise, we can assume this is a diagonal. We will find the other diagonal using math.
                # Find the center of the potential square then use the diagonal vector to travel to where the other corners would be.

                diagonal_vec = (x2-x1, y2-y1)r
                center_of_square = ((x1+x2)/2, (y1+y2)/2)

                x3, y3 = center_of_square[0] - diagonal_vec[1]/2, center_of_square[1] + diagonal_vec[0]/2
                x4, y4 = center_of_square[0] + diagonal_vec[1]/2, center_of_square[1] - diagonal_vec[0]/2

                if (x3, y3) in tree_locations and (x4, y4) in tree_locations:
                    seen_squares += 1
        return seen_squares//4



    return part2()





if __name__=='__main__':
    print(day3())
