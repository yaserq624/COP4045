# Yaser Qazait
# COP4045 - Homework 2
# Problem 3: Social Network

import csv


def add_user(sn: dict, username: str, fullname: str) -> bool:
    """Add a new user to the social network."""
    try:
        if username in sn:
            return False

        sn[username] = (fullname, [])
        return True

    except Exception as error:
        print(f"Error adding user: {error}")
        raise


def add_friend(sn: dict, user1: str, user2: str) -> bool:
    """Create a mutual friendship between two users."""
    try:
        if user1 not in sn or user2 not in sn:
            return False

        if user1 == user2:
            return False

        if user2 not in sn[user1][1]:
            sn[user1][1].append(user2)

        if user1 not in sn[user2][1]:
            sn[user2][1].append(user1)

        return True

    except Exception as error:
        print(f"Error adding friend: {error}")
        raise


def get_friends(sn: dict, user1: str, distance: int) -> list:
    """Return all friends within the specified link distance."""
    try:
        if user1 not in sn or distance <= 0:
            return []

        visited = {user1}
        current = [user1]
        result = []

        for _ in range(distance):
            next_level = []

            for username in current:
                for friend in sn[username][1]:
                    if friend not in visited:
                        visited.add(friend)
                        result.append(friend)
                        next_level.append(friend)

            current = next_level

            if not current:
                break

        return result

    except Exception as error:
        print(f"Error finding friends: {error}")
        raise


def save_network(filename: str, sn: dict) -> None:
    """Save the social network to a CSV file."""
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            for username, (fullname, friends) in sn.items():
                writer.writerow([username, fullname] + friends)

    except Exception as error:
        print(f"Error saving network: {error}")
        raise


def load_network(filename: str) -> dict:
    """Load a social network from a CSV file."""
    try:
        sn = {}

        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) < 2:
                    raise ValueError("Invalid CSV row.")

                username = row[0]
                fullname = row[1]
                friends = row[2:]

                sn[username] = (fullname, friends)

        return sn

    except Exception as error:
        print(f"Error loading network: {error}")
        raise


def test() -> None:
    """Run tests for the social network functions."""
    print("\nProblem 3(g): Extra Credit Tests")

    sn = {}

    assert add_user(sn, "alice", "Alice Smith")
    assert not add_user(sn, "alice", "Alice Smith")
    assert add_user(sn, "maria", "Maria Cortez")

    assert add_friend(sn, "alice", "maria")
    assert not add_friend(sn, "alice", "unknown")

    assert get_friends(sn, "alice", 1) == ["maria"]
    assert get_friends(sn, "unknown", 1) == []

    save_network("test_network.csv", sn)
    loaded = load_network("test_network.csv")

    assert loaded == sn

    print("All basic tests passed.")


def main() -> None:
    """Test all social network functions."""
    print("Yaser Qazait - Homework 2 - Problem 3")

    sn = {}

    print("\nProblem 3(a): Add Users")

    print(add_user(sn, "alice", "Alice Smith"))
    print(add_user(sn, "maria", "Maria Cortez"))
    print(add_user(sn, "joe", "Joseph Adams"))
    print(add_user(sn, "eve", "Evelyn Cooper"))
    print(add_user(sn, "david", "David Benson"))

    print("\nProblem 3(b): Add Friends")

    print(add_friend(sn, "alice", "maria"))
    print(add_friend(sn, "maria", "joe"))
    print(add_friend(sn, "joe", "eve"))
    print(add_friend(sn, "maria", "david"))

    print("\nSocial Network:")
    print(sn)

    print("\nProblem 3(c): Get Friends")

    print("Alice, distance 1:", get_friends(sn, "alice", 1))
    print("Alice, distance 2:", get_friends(sn, "alice", 2))
    print("Alice, distance 3:", get_friends(sn, "alice", 3))

    print("\nProblem 3(d): Save Network")

    save_network("social_network.csv", sn)
    print("Network saved to social_network.csv")

    print("\nProblem 3(e): Load Network")

    loaded = load_network("social_network.csv")
    print(loaded)

    print("\nProblem 3(f): Main Test Complete")

    test()


if __name__ == "__main__":
    main()