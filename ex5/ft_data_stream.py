#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_stream.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/19 03:15:48 by loandria            #+#    #+#            #
#   Updated: 2026/08/05 19:16:01 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = [
        "run", "eat", "sleep", "grab", "move", "climb",
        "swim", "use", "release"]
    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield (player, action)


def consume_event(events: list[tuple[str, str]]) -> typing.Generator[
                                                tuple[str, str], None, None]:
    while events:
        index = random.randint(0, len(events) - 1)
        event = events[index]
        events[:] = events[:index] + events[index + 1:]
        yield event


def ft_data_stream() -> None:
    print("=== Game Data Stream Processor ===")
    event_gen = gen_event()

    for i in range(10):
        event = next(event_gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    sample_events = []
    for _ in range(5):
        new_ev = next(event_gen)
        sample_events += [new_ev]

    print(f"Built list of 10 events: {sample_events}")

    for event in consume_event(sample_events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {sample_events}")


if __name__ == "__main__":
    ft_data_stream()
