from collections import Counter
import heapq
import aocd


def day1():
    ids = aocd.get_data(day=1, year=2026).split("\n")
    c = list(Counter(ids).items())
    max_heap = []
    min_heap = []
    for id, count in c:
        heapq.heappush_max(max_heap, (count, id))
        heapq.heappush(min_heap, (count, id))


    result_max = 1
    for _ in range(3):
        result_max *= int(heapq.heappop_max(max_heap)[1])

    result_min = 1
    for _ in range(3):
        result_min *= int(heapq.heappop(min_heap)[1])

    return (result_max, result_min)

if __name__ == "__main__":
    print(day1())
