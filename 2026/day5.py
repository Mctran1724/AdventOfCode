from collections.abc import Callable
from itertools import chain, product
from collections import deque
from tqdm import tqdm

import aocd
from typing_extensions import Iterable

def backspace(display: str) -> str:
    if len(display) == 1:
        return '0'
    else:
        return display[:-1]

def octal(display: str) -> str:
    result = oct(int(display))[2:]
    if len(result) > 4:
        return display
    else:
        return result

def substitute(display: str, a: str, b: str) -> str:
    buffer = [b if char == a else char for char in display]
    return "".join(buffer)

def divide(display: str, a: str) -> str:
    return str(int(display)//int(a))

def multiply(display: str, a: str) -> str:
    result = str(int(display) * int(a))
    if len(result) > 4:
        return display
    else:
        return result

def push_back(display: str, a: str) -> str:
    if display == '0':
        return a
    result = display + a
    if len(result) > 4:
        return display
    else:
        return result

def parse(display: str, button: str):
    button = button.strip('[]')
    if button == 'bksp':
        return backspace(display)
    elif button == 'oct':
        return octal(display)
    elif "->" in button:
        return substitute(display, *button.split('->'))
    elif button[0] == '/':
        return divide(display, button[1])
    elif button[0] == '*':
        return multiply(display, button[1])
    else:
        return push_back(display, button[0])

def sum_combinations(valid_button_combinations: Iterable) -> int:
    result = set()
    for sequence in tqdm(valid_button_combinations):
        current_display = '0'
        for button in sequence:
            current_display = parse(current_display, button)
        result.add(int(current_display))
    return sum(result)

def part1(buttons: list[str]) -> int:
    # Cartesian product is permutations with replacement of length repeat
    valid_button_combinations = chain(product(buttons, repeat = 1), product(buttons, repeat = 2) ,product(buttons, repeat = 3))
    return sum_combinations(valid_button_combinations)

def part2(buttons: list[str]) -> int:
    # graph search between string to string to avoid revisiting neighbors are whatever is reachable from buttons
    frontier = deque()
    frontier.append("0")

    seen = set()
    seen.add('0')

    while frontier:
        current_display = frontier.popleft()

        neighbors: list[str] = [parse(current_display, button) for button in buttons]

        for neighbor in neighbors:
            if neighbor not in seen:
                frontier.append(neighbor)
                seen.add(neighbor)

    return sum(int(x) for x in seen)


if __name__=="__main__":
    buttons = aocd.get_data(day = 5, year = 2026).split(' ')
    # buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]".split(' ')
    print(part2(buttons))
