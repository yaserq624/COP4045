# Yaser Qazait
# COP4045 - Homework 2 - Problem 4

import csv
from collections import defaultdict


def read_csv(filename, has_header=False):
    """Read a CSV file and return its rows."""
    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        if has_header:
            next(reader, None)
        return list(reader)


def movie_key(title, year):
    """Create a consistent movie identifier."""
    return (title.strip().casefold(), year.strip())


def display_top_collaborations(limit=10):
    """Rank director-actor pairs by top-rated movies together."""
    rated_rows = read_csv("imdb-top-rated.csv", has_header=True)
    cast_rows = read_csv("imdb-top-casts.csv")

    rated_movies = {
        movie_key(row[1], row[2])
        for row in rated_rows
        if len(row) >= 3
    }

    collaborations = defaultdict(int)

    for row in cast_rows:
        if len(row) < 4:
            continue

        title, year, director = row[:3]

        if movie_key(title, year) not in rated_movies:
            continue

        for actor in row[3:]:
            actor = actor.strip()
            if director.strip() and actor:
                collaborations[(director.strip(), actor)] += 1

    ranking = sorted(
        collaborations.items(),
        key=lambda item: (-item[1], item[0][0], item[0][1])
    )

    print("\nProblem 4(a): Top Director-Actor Collaborations")
    print("Rank | Director | Actor | Number of Top-Rated Movies")

    for rank, ((director, actor), count) in enumerate(ranking[:limit], 1):
        print(f"{rank:>4} | {director} | {actor} | {count}")

    return ranking


def parse_box_office(value):
    """Convert a box-office amount to a number."""
    cleaned = value.replace("$", "").replace(",", "").strip()
    return float(cleaned)


def display_top_actors(limit=10):
    """Rank actors by combined USA box office of top-grossing movies."""
    grossing_rows = read_csv("imdb-top-grossing.csv", has_header=True)
    cast_rows = read_csv("imdb-top-casts.csv")

    grossing_movies = {}

    for row in grossing_rows:
        if len(row) < 4:
            continue

        try:
            grossing_movies[movie_key(row[1], row[2])] = parse_box_office(row[3])
        except ValueError:
            continue

    actor_totals = defaultdict(float)

    for row in cast_rows:
        if len(row) < 4:
            continue

        title, year = row[:2]
        gross = grossing_movies.get(movie_key(title, year))

        if gross is None:
            continue

        # Count an actor only once per movie.
        actors = {actor.strip() for actor in row[3:] if actor.strip()}

        for actor in actors:
            actor_totals[actor] += gross

    ranking = sorted(
        actor_totals.items(),
        key=lambda item: (-item[1], item[0])
    )

    print("\nProblem 4(b): Top Actors by Total USA Box Office")
    print("Rank | Actor | Total USA Box Office")

    for rank, (actor, total) in enumerate(ranking[:limit], 1):
        print(f"{rank:>4} | {actor} | ${total:,.2f}")

    return ranking


def main():
    """Display the first ten results of both rankings."""
    print("Yaser Qazait - Homework 2 - Problem 4")

    try:
        display_top_collaborations(10)
        display_top_actors(10)
    except FileNotFoundError as error:
        print(f"Missing CSV file: {error.filename}")
        print("Place all three IMDb CSV files in the Homework2 folder.")
    except (OSError, csv.Error) as error:
        print(f"Error reading CSV files: {error}")


if __name__ == "__main__":
    main()