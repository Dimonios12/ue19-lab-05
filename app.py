#!/usr/bin/env python3
"""Affiche une blague aléatoire grâce à l'Official Joke API (https://official-joke-api.appspot.com)."""

import sys

import requests

API_URL = "https://official-joke-api.appspot.com/random_joke"
TIMEOUT = 10  # secondes


def get_joke() -> dict:
    """Interroge l'API et retourne la blague sous forme de dictionnaire."""
    response = requests.get(API_URL, timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


def main() -> int:
    try:
        joke = get_joke()
    except requests.exceptions.RequestException as error:
        print(f"Erreur lors de l'appel à l'API : {error}", file=sys.stderr)
        return 1

    print(f"[{joke.get('type', 'general')}]")
    print(joke.get("setup", ""))
    print(f"  -> {joke.get('punchline', '')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
