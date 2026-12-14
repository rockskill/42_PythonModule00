#!/usr/bin/env python3


def ft_count_harvest_iterative() -> None:
    try:
        days_until_harvest: int = int(input('Days until harvest: '))
    except ValueError as e:
        print(f'Exception caught: "{e}"')
        return
    if days_until_harvest < 0:
        print('Number of days cannot be negative!')
        return
    for i in range(1, days_until_harvest + 1):
        print(f'Day {i}')
    print('Harvest time!')


"""
# TEST CASES
# (< 1)
# (>= 1)
if __name__ == "__main__":
    ft_count_harvest_iterative()
"""
