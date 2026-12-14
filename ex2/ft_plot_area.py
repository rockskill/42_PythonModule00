#!/usr/bin/env python3


def ft_plot_area() -> None:
    try:
        length: int = int(input('Enter length: '))
    except ValueError as e:
        print(f'Exception caught: "{e}"')
        return
    try:
        width: int = int(input('Enter width: '))
    except ValueError as e:
        print(f'Exception caught: "{e}"')
        return
    if length > 0 and width > 0:
        print(f'Plot area: {length * width}')


"""
if __name__ == "__main__":
    ft_plot_area()
"""
