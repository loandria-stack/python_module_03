#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_coordinate_system.py                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/19 02:09:26 by loandria            #+#    #+#            #
#   Updated: 2026/08/05 18:44:03 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        user_input = input(
            "Enter new coordinates as floats in format 'x,y,z': ")
        parts = user_input.split(',')
        try:
            parts1, parts2, parts3 = parts
        except ValueError:
            print("Invalid syntax")
            continue
        x_str, y_str, z_str = parts
        try:
            x = float(x_str.strip())
            y = float(y_str.strip())
            z = float(z_str.strip())
            return (x, y, z)
        except ValueError as e:
            bad_value = None
            for value in (x_str, y_str, z_str):
                try:
                    float(value.strip())
                except ValueError:
                    bad_value = value.strip()
                    break
            print(f"Error on parameter '{bad_value}': {e}")


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    distance_to_center = math.sqrt(pos1[0]**2 + pos1[1]**2 + pos1[2]**2)
    print(f"Distance to center: {distance_to_center:.4f}")

    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    distance_between = math.sqrt(
        (pos2[0] - pos1[0])**2 +
        (pos2[1] - pos1[1])**2 +
        (pos2[2] - pos1[2])**2)
    print(
        f"Distance between the 2 sets of coordinates: {distance_between:.4f}"
        )


if __name__ == "__main__":
    try:
        ft_coordinate_system()
    except BaseException as e:
        print(e)
