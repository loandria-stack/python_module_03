#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_achievement_tracker.py                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/19 02:33:04 by loandria            #+#    #+#            #
#   Updated: 2026/06/18 03:26:40 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random

all_list = [
    "First Steps", "Master Explorer", "Treasure Hunter", "Survivor",
    "Speed Runner", "Crafting Genius", "Boss Slayer", "World Savior",
    "Collector Supreme", "Sharp Mind", "Unstoppable", "Strategist",
    "Hidden Path Finder", "Untouchable"
]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 10)
    selected = random.sample(all_list, count)
    return set(selected)


def ft_achievement_tracker():
    random.seed(42)

    print("=== Achievement Tracker System ===")

    players = {
        "Alice": gen_player_achievements(),
        "Bob": gen_player_achievements(),
        "Charlie": gen_player_achievements(),
        "Dylan": gen_player_achievements()
    }

    for player in ["Alice", "Bob", "Charlie", "Dylan"]:
        print(f"Player {player}: {players[player]}")

    all_distinct = set.union(players["Alice"],
                             players["Bob"], players["Charlie"],
                             players["Dylan"])
    print(f"All distinct achievements: {all_distinct}")

    common = set.intersection(players["Alice"],
                              players["Bob"],
                              players["Charlie"], players["Dylan"])
    print(f"Common achievements: {common}")

    for name in ["Alice", "Bob", "Charlie", "Dylan"]:
        others = set()
        for other_name in players:
            if other_name != name:
                others = set.union(others, players[other_name])

        only_this_player = set.difference(players[name], others)
        print(f"Only {name} has: {only_this_player}")

    full_reference_set = set(all_list)
    for name in ["Alice", "Bob", "Charlie", "Dylan"]:
        missing = set.difference(full_reference_set, players[name])
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    ft_achievement_tracker()


# === Achievement Tracker System ===
# Player Alice: {'Crafting Genius', 'World Savior', 'Master Explorer',
#  'Collector Supreme', 'Untouchable',
# 'Boss Slayer'}

# Player Bob: {'Crafting Genius', 'Strategist', 'World Savior', 'Maste
# r Explorer', 'Unstoppable', '
# Collector Supreme', 'Untouchable'}

# Player Charlie: {'Strategist', 'Speed Runner', 'Survivor', 'Master E
# xplorer', 'Treasure Hunter', 'First
# Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind'}

# Player Dylan: {'Strategist', 'Speed Runner', 'Unstoppable', 'Untouch
# able', 'Boss Slayer'}
# All distinct achievements: {'Crafting Genius', 'Strategist', 'World
# Savior', 'Speed Runner', 'Survivor',
# 'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps',
# 'Collector Supreme', '
# Untouchable', 'Sharp Mind', 'Boss Slayer'}

# Common achievements: {'Untouchable'}

# Only Alice has: set()

# Only Bob has: set()

# Only Charlie has: {'Survivor', 'Treasure Hunter', 'First Steps', 'Sh
# arp Mind'}
# Only Dylan has: set()

# Alice is missing: {'Strategist', 'Speed Runner', 'Survivor', 'Treasu
# re Hunter', 'Unstoppable', 'Hidden
# Path Finder', 'First Steps', 'Sharp Mind'}

# Bob is missing: {'Speed Runner', 'Survivor', 'Treasure Hunter', 'Hid
# den Path Finder', 'First Steps', '
# Sharp Mind', 'Boss Slayer'}

# Charlie is missing: {'Crafting Genius', 'World Savior', 'Hidden Path
#  Finder', 'Unstoppable', 'Boss
# Slayer'}

# Dylan is missing: {'Crafting Genius', 'World Savior', 'Survivor', 'M
# aster Explorer', 'Treasure Hunter',
# 'Hidden Path Finder', 'First Steps', 'Collector Supreme', 'Sharp Min
# d'}
