#!/usr/bin/env python3


def ft_count_harvest_recursive(days_until_harvest: int | None = None) -> None:
    if days_until_harvest is None:
        try:
            days_until_harvest = int(input('Days until harvest: '))
        except ValueError as e:
            print(f'Exception caught: "{e}"')
            return
        if days_until_harvest < 0:
            print('Number of days cannot be negative!')
            return
        ft_count_harvest_recursive(days_until_harvest)
        print("Harvest time!")
        return
    if days_until_harvest > 0:
        ft_count_harvest_recursive(days_until_harvest - 1)
        print(f'Day {days_until_harvest}')


"""
# TEST CASES
# (< 1)
# (>= 1)
if __name__ == "__main__":
    ft_count_harvest_recursive()
"""
