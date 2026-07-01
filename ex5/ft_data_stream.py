#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_stream.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/19 03:15:48 by loandria            #+#    #+#            #
#   Updated: 2026/05/19 03:38:24 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import typing
import random


def gen_event() -> typing.Generator[tuple, None, None]:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = [
        "run", "eat", "sleep", "grab", "move", "climb",
        "swim", "use", "release"]
    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield (player, action)


def consume_event(event_list: list) -> typing.Generator[tuple, None, None]:
    while len(event_list) > 0:
        index = random.randrange(len(event_list))
        event = event_list.pop(index)
        yield event


def ft_data_stream():
    print("=== Game Data Stream Processor ===")
    random.seed(42)

    event_gen = gen_event()

    for i in range(1000):
        event = next(event_gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    sample_events = []
    for _ in range(10):
        sample_events.append(next(event_gen))

    print(f"Built list of 10 events: {sample_events}")

    for event in consume_event(sample_events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {sample_events}")


if __name__ == "__main__":
    ft_data_stream()

# === Game Data Stream Processor ===
# Event 0: Player bob did action run
# Event 1: Player alice did action eat
# Event 2: Player bob did action sleep
# Event 3: Player bob did action grab
# Event 4: Player dylan did action run
# Event 5: Player bob did action move
# Event 6: Player alice did action move
# Event 7: Player dylan did action move
# Event 8: Player alice did action climb
# Event 9: Player bob did action sleep
# Event 10: Player bob did action run
# Event 11: Player bob did action swim
# Event 12: Player dylan did action swim
# Event 13: Player charlie did action sleep
# Event 14: Player charlie did action sleep
# [...]
# Event 992: Player dylan did action eat
# Event 993: Player alice did action sleep
# Event 994: Player charlie did action move
# Event 995: Player charlie did action climb
# Event 996: Player bob did action release
# Event 997: Player bob did action grab
# Event 998: Player bob did action move
# Event 999: Player alice did action move
# Built list of 10 events: [('charlie', 'move'), ('dylan', 'grab'),
# ('alice', 'use'), ('alice', 'use'), ('
# charlie', 'swim'), ('bob', 'run'), ('charlie', 'move'),
# ('dylan', 'climb'), ('alice', 'use'), ('bob
# ', 'release')]
# Got event from list: ('charlie', 'swim')
# Remains in list: [('charlie', 'move'), ('dylan', 'grab'),
# ('alice', 'use'), ('alice', 'use'), ('bob', '
# run'), ('charlie', 'move'), ('dylan', 'climb'),
# ('alice', 'use'), ('bob', 'release')]
# Got event from list: ('alice', 'use')
# Remains in list: [('charlie', 'move'), ('dylan', 'grab'),
# ('alice', 'use'), ('bob', 'run'), ('charlie',
# 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
# Got event from list: ('charlie', 'move')
# Remains in list: [('dylan', 'grab'), ('alice', 'use'),
# ('bob', 'run'), ('charlie', 'move'), ('dylan', '
# climb'), ('alice', 'use'), ('bob', 'release')]
# Got event from list: ('charlie', 'move')
# Remains in list: [('dylan', 'grab'), ('alice', 'use'),
# ('bob', 'run'), ('dylan', 'climb'), ('alice', '
# use'), ('bob', 'release')]
# Got event from list: ('alice', 'use')
# Remains in list: [('dylan', 'grab'), ('bob', 'run'),
# ('dylan', 'climb'), ('alice', 'use'), ('bob', '
# release')]
# Got event from list: ('bob', 'release')
# Remains in list: [('dylan', 'grab'), ('bob', 'run'),
# ('dylan', 'climb'), ('alice', 'use')]
# Got event from list: ('bob', 'run')
# Remains in list: [('dylan', 'grab'), ('dylan', 'climb'), ('alice', 'use')]
# Got event from list: ('dylan', 'climb')
# Remains in list: [('dylan', 'grab'), ('alice', 'use')]
# Got event from list: ('alice', 'use')
# Remains in list: [('dylan', 'grab')]
# Got event from list: ('dylan', 'grab')
# Remains in list: []
