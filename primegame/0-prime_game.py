#!/usr/bin/python3
"""Determine the winner of the Prime Game."""


def isWinner(x, nums):
    """Return the player who wins the most rounds."""
    if not nums:
        return None

    max_n = max(nums)

    # Generate prime numbers using the Sieve of Eratosthenes.
    is_prime = [True] * (max_n + 1)
    is_prime[0] = False

    if max_n >= 1:
        is_prime[1] = False

    for number in range(2, int(max_n ** 0.5) + 1):
        if is_prime[number]:
            for multiple in range(
                number * number, max_n + 1, number
            ):
                is_prime[multiple] = False

    # Build a running count of prime numbers.
    prime_count = [0] * (max_n + 1)

    for number in range(1, max_n + 1):
        prime_count[number] = (
            prime_count[number - 1] + is_prime[number]
        )

    maria_wins = 0
    ben_wins = 0

    # Determine the winner of each round.
    for n in nums[:x]:
        if prime_count[n] % 2 == 1:
            maria_wins += 1
        else:
            ben_wins += 1

    if maria_wins > ben_wins:
        return "Maria"
    elif ben_wins > maria_wins:
        return "Ben"

    return None
