#!/usr/bin/env python3


def ft_plant_age() -> None:
    try:
        plant_age: int = int(input('Enter plant age in days: '))
    except ValueError as e:
        print(f'Exception caught: "{e}"')
        return
    if plant_age > 60:
        print('Plant is ready to harvest!')
    else:
        print('Plant needs more time to grow.')


"""
# TEST CASES
# 1. (> 60);
# 2. (<= 60).
if __name__ == "__main__":
    ft_plant_age()
"""
