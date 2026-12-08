import aocd
from collections import defaultdict

"""
Build adjacency list of lights. Since connections are non directional, we should also add the reverses
"""

def parse_adjacency_list(graph: list[str]) -> dict[int, set[int]]:
    adjacency_list = defaultdict(set)
    nodes = set()

    for line in graph:
        key, value_string = line.split("-")
        values = value_string.split(',')
        nodes.add(key)


    return adjacency_list



def part1(instructions: list[str]) -> int:
    pass


if __name__=="__main__":
    instructions = aocd.get_data(day=6, year=2026).split("\n")
    instructions = ['7-8',
                    '6-9,8',
                    '1-4,6',
                    '5-7,6,2',
                    '9-2,4',
                    '3-1',
                    '8-3']
    print(parse_adjacency_list(instructions))
