#!/usr/bin/env python3


def ft_water_reminder() -> None:
    try:
        days_since_last_watering: int = int(
            input('Days since last watering: ')
        )
    except ValueError as e:
        print(f'Exception caught: "{e}"')
        return
    if days_since_last_watering > 2:
        print('Water the plants!')
    else:
        print('Plants are fine')


"""
# TEST CASES
# (< 2)
# (>= 2)
if __name__ == "__main__":
    ft_water_reminder()
"""
