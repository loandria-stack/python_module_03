#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_inventory_system.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/19 03:04:05 by loandria            #+#    #+#            #
#   Updated: 2026/06/18 03:34:01 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def ft_inventory_system():
    print("=== Inventory System Analysis ===")
    inventory = {}

    for arg in sys.argv[1:]:
        if ':' not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue

        item, quantity_str = arg.split(':', 1)
        item = item.strip()
        quantity_str = quantity_str.strip()

        try:
            quantity = int(quantity_str)
        except ValueError as e:
            print(f"Quantity error for '{item}': {e}")
            continue

        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue

        inventory[item] = quantity

    print(f"Got inventory: {inventory}")
    items = list(inventory.keys())
    print(f"Item list: {items}")

    total_qty = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total_qty}")

    for item, qty in inventory.items():
        percentage = (qty / total_qty) * 100 if total_qty > 0 else 0
        print(f"Item {item} represents {percentage:.1f}%")

    if inventory:
        most_item = max(inventory, key=inventory.get)
        least_item = min(inventory, key=inventory.get)
        print(
            f"Item most abundant: {most_item} "
            f"with quantity {inventory[most_item]}"
        )
        print(
            f"Item least abundant: {least_item} "
            f"with quantity {inventory[least_item]}"
        )

    new_item = "magic_item"
    if new_item not in inventory:
        inventory[new_item] = 1
        print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()


# $> python3 ft_inventory_system.py sword:1 potion:5
# shield:2 armor:3 helmet:1 sword:2 hello key:value
# === Inventory System Analysis ===
# Redundant item 'sword' - discarding
# Error - invalid parameter 'hello'
# Quantity error for 'key': invalid literal for int() with base 10: 'value'
# Got inventory:
# {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1}
# Item list: ['sword', 'potion', 'shield', 'armor', 'helmet']
# Total quantity of the 5 items: 12
# Item sword represents 8.3%
# Item potion represents 41.7%
# Item shield represents 16.7%
# Item armor represents 25.0%
# Item helmet represents 8.3%
# Item most abundant: potion with quantity 5
# Item least abundant: sword with quantity 1
# Updated inventory: {'sword': 1, 'potion':
# 5, 'shield': 2, 'armor': 3, 'helmet': 1, 'magic_item': 1}


# === Inventory System Analysis ===
# Redundant item 'sword' - discarding
# Error - invalid parameter 'hello'
# Quantity error for 'key': invalid literal for int() with base 10: 'value'
# Got inventory: {'sword': 1, 'potion': 5,
# 'shield': 2, 'armor': 3, 'helmet': 1}
# Item list: ['sword', 'potion',
# 'shield', 'armor', 'helmet']
# Total quantity of the 5 items: 12
# Item sword represents 8.3%
# Item potion represents 41.7%
# Item shield represents 16.7%
# Item armor represents 25.0%
# Item helmet represents 8.3%
# Item most abundant: potion with quantity 5
# Item least abundant: sword with quantity 1
# Updated inventory: {'sword': 1, 'potion': 5, 'shield': 2,
# 'armor': 3, 'helmet': 1, 'magic_item': 1}
