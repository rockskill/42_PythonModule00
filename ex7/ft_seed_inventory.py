#!/usr/bin/env python3


def ft_seed_inventory(seed_type: str | None = None,
                      quantity: int | None = None,
                      unit: str | None = None) -> None:
    if unit is None or unit not in ['packets', 'grams', 'area']:
        print('Unknown unit type')
    elif seed_type is not None and\
            quantity is not None and quantity >= 0:
        seed_type = seed_type.capitalize()
        print(f'{seed_type} seeds: {quantity} {unit} available')


"""
if __name__ == "__main__":
    # ft_seed_inventory()
    # ft_seed_inventory(unit='packs')
    # ft_seed_inventory(unit='packets')
    # ft_seed_inventory(seed_type='tomato', unit='packets')
    # ft_seed_inventory(quantity=2, unit='packets')
    # ft_seed_inventory(seed_type='tomato', quantity=-1, unit='packets')
    # ft_seed_inventory(seed_type='tomato', quantity=2, unit='packets')
"""
