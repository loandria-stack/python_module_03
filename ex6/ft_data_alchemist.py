#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_alchemist.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/19 03:31:25 by loandria            #+#    #+#            #
#   Updated: 2026/08/04 12:11:31 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random


def ft_data_alchemist() -> None:
    print("=== Game Data Alchemist ===\n")
    players = ["Alice", "bob", "Charlie", "dylan",
               "Emma", "Gregory", "john", "kevin", "Liam"]
    print(f"Initial list of players: {players}")
    player_len = len(players)
    capitalized_name = [name.capitalize() for name in players]
    only_capitalized = [
        name_c for name_c in players if name_c == name_c.capitalize()
        ]
    full_dict = {i: random.randint(1, 1000) for i in players}
    sum_total = sum(full_dict[key] for key in full_dict)
    av_score = sum_total / player_len
    new_dict = {
        key: full_dict[key] for key in full_dict if full_dict[key] > av_score
        }
    print(f"New list with all names capitalized: {capitalized_name}")
    print(f"New list of capitalized names only: {only_capitalized}\n")
    print(f"Score dict: {full_dict}")
    print(f"Score average is {av_score:.2f}")
    print(f"High scores: {new_dict}")


if __name__ == "__main__":
    ft_data_alchemist()
