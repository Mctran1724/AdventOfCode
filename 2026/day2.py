import aocd
from collections import Counter

# Part 1 the input is small, just simulate it and don't worry about incurring quadratic time.
# Part 2 we can use a greedy approach. Trivially you should put the reds all one after another, then simply go backwards from there  All of the violets, then all of the blues and so on.

def day2():
    waypoints = "roygbv"
    instructions = aocd.get_data(day=2, year=2026)
    c = Counter(instructions)
    optimized_instructions = "".join([
        c[letter] * letter for letter in "rvbgyo"
        ])
    #print(instructions)
    #print(optimized_instructions)
    # prep for part 2
    #

    def find_dist(instr: str) -> int:

        position = 0
        distance_travelled = 0

        for target_waypoint in instr:
            if target_waypoint == waypoints[position]:
                distance_travelled += 6
            else:
                while target_waypoint != waypoints[position]:
                    position = (position + 1) % 6
                    distance_travelled += 1

        return distance_travelled

    return find_dist(instructions), find_dist(optimized_instructions)


if __name__=="__main__":
    print(day2())
