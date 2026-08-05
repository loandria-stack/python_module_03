#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_inventory_system.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/19 03:04:05 by loandria            #+#    #+#            #
#   Updated: 2026/08/05 19:03:33 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def ft_inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    if len(sys.argv) == 1:
        print("No arguments provided! Usage: Python <item_name>:<quantity>")
        return

    inventory = {}

    for arg in sys.argv[1:]:
        if ':' not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue

        item, quantity_str = arg.split(':', 1)
        print(item, quantity_str)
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

    for item in inventory:
        qty = inventory[item]
        percentage = (qty / total_qty) * 100 if total_qty > 0 else 0
        print(f"Item {item} represents {percentage:.1f}%")

    if inventory:
        first_item = list(inventory.keys())[0]
        most_item = first_item
        least_item = first_item
        max_qty = inventory[first_item]
        min_qty = inventory[first_item]

        for item in inventory:
            qty = inventory[item]
            if qty > max_qty:
                max_qty = qty
                most_item = item
            if qty < min_qty:
                min_qty = qty
                least_item = item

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
