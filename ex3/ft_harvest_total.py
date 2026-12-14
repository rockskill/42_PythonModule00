#!/usr/bin/env python3


def ft_harvest_total() -> None:
    try:
        harvest_day_1: int = int(input('Day 1 harvest: '))
    except ValueError as e:
        print(f'Exception caught: "{e}"')
        return
    try:
        harvest_day_2: int = int(input('Day 2 harvest: '))
    except ValueError as e:
        print(f'Exception caught: "{e}"')
        return
    try:
        harvest_day_3: int = int(input('Day 3 harvest: '))
    except ValueError as e:
        print(f'Exception caught: "{e}"')
        return
    if harvest_day_1 >= 0 and harvest_day_2 >= 0 and harvest_day_3 >= 0:
        print(
            f'Total harvest: {harvest_day_1 + harvest_day_2 + harvest_day_3}'
        )


"""
if __name__ == "__main__":
    ft_harvest_total()
"""
