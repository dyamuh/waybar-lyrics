#!/usr/bin/env python3

import json
import time
import sys
import subprocess
import requests
from bisect import bisect_right

API = "https://test-0k.onrender.com"
MAX_LENGTH = 70

current_song = None
lyrics = []
times = []


def output(text, tooltip, cls="playing"):
    print(json.dumps({
        "text": text,
        "tooltip": tooltip,
        "class": cls
    }), flush=True)


def metadata():
    try:
        data = subprocess.check_output(
            [
                "playerctl",
                "metadata",
                "--format",
                "{{title}}\n{{artist}}"
            ],
            stderr=subprocess.DEVNULL
        ).decode().splitlines()

        if len(data) != 2:
            return None

        return data[0], data[1]

    except Exception:
        return None


def position():
    try:
        return float(
            subprocess.check_output(
                ["playerctl", "position"],
                stderr=subprocess.DEVNULL
            )
        ) * 1000
    except Exception:
        return 0


def fetch_lyrics(title, artist):
    try:
        data = requests.get(
            API + "/lyrics/",
            params={
                "artist": artist,
                "song": title,
                "timestamps": "true"
            },
            timeout=5
        ).json()["data"]

        return [
            (x["start_time"], x["text"])
            for x in data.get("timed_lyrics", [])
        ]

    except Exception:
        return []


def current_line(pos):
    if not times:
        return ""

    index = bisect_right(times, pos) - 1

    if index < 0:
        return lyrics[0]

    return lyrics[index]


def load_song(song):
    global current_song, lyrics, times

    if song == current_song:
        return

    result = fetch_lyrics(
        song[0],
        song[1]
    )

    if result:
        current_song = song
        times = [x[0] for x in result]
        lyrics = [x[1] for x in result]


def main():
    while True:
        song = metadata()

        if not song:
            output("♪", "No music playing", "idle")
            time.sleep(2)
            continue

        load_song(song)

        lyric = current_line(position())

        if len(lyric) > MAX_LENGTH:
            lyric = lyric[:MAX_LENGTH - 3] + "..."

        output(
            "♪ " + lyric,
            f"{song[0]}\n{song[1]}"
        )

        time.sleep(0.25)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
