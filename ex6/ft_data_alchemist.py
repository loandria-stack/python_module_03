#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_alchemist.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/19 03:31:25 by loandria            #+#    #+#            #
#   Updated: 2026/05/19 03:37:46 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random


def ft_data_alchemist():
    print("=== Game Data Alchemist ===")
    random.seed(42)

    players = ["Alice", "bob", "Charlie", "dylan",
               "Emma", "Gregory", "john", "kevin", "Liam"]
    print(f"Initial list of players: {players}")

    capitalized_players = [player.capitalize() for player in players]
    print(f"New list with all names capitalized: {capitalized_players}")

    filtered_players = [player for player in players if player[0].isupper()]
    print(f"New list of capitalized names only: {filtered_players}")

    scores = {player: random.randint(0, 1000)
              for player in capitalized_players}
    print(f"Score dict: {scores}")

    average_score = sum(scores.values()) / len(scores) if scores else 0
    print(f"Score average is {average_score:.2f}")

    high_scores = {player: score for player,
                   score in scores.items() if score > average_score}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    ft_data_alchemist()

#     === Game Data Alchemist ===
# Initial list of players: ['Alice', 'bob', 'Charlie', 'dylan', 'Emma',
# 'Gregory', 'john', 'kevin', 'Liam
# ']
# New list with all names capitalized: ['Alice', 'Bob', 'Charlie', 'Dylan',
# 'Emma', 'Gregory', 'John', '
# Kevin', 'Liam']
# New list of capitalized names only: ['Alice', 'Charlie',
# 'Emma', 'Gregory', 'Liam']
# Score dict: {'Alice': 263, 'Bob': 666, 'Charlie': 907,
# 'Dylan': 170, 'Emma': 568, 'Gregory': 446, 'John
# ': 90, 'Kevin': 527, 'Liam': 54}
# Score average is 410.11
# High scores: {'Bob': 666, 'Charlie': 907,
# 'Emma': 568, 'Gregory': 446, 'Kevin': 527}
