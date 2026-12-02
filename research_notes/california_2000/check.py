"""Reconstruct Bush's first-versus-seventh comparison in California in 2000."""

import csv
from pathlib import Path
from statistics import correlation, linear_regression, mean


def main():
    # California's August 17 draw ordered all letters, including surname ties.
    alphabet = "itfgjswrnmkuyldcqahxoebvpz"
    assert len(set(alphabet)) == 26
    with Path(__file__).with_name("assembly_districts.csv").open() as file:
        records = [
            {key: int(count) for key, count in row.items()}
            for row in csv.DictReader(file)
        ]
    candidates = list(records[0])[3:]
    order = sorted(candidates, key=lambda s: list(map(alphabet.index, s)))
    print("District 1 order:", ", ".join(order))
    assert [row["district"] for row in records] == list(range(1, 81))
    assert sum(row["bush"] for row in records) == 4567429
    assert sum(row["gore"] for row in records) == 5861203
    shares = {position: [] for position in range(1, 8)}
    for row in records:
        position = 1 + (order.index("bush") - (row["district"] - 1)) % 7
        registration = 100 * row["registered_republican"] / row["registered"]
        vote = 100 * row["bush"] / sum(row[name] for name in candidates)
        shares[position].append((registration, vote))

    reg_means = {}
    vote_means = {}
    for position, pairs in shares.items():
        regs, votes = zip(*pairs)
        reg_means[position] = mean(regs)
        vote_means[position] = mean(votes)
        print(
            f"Position {position}, {len(pairs)} districts: "
            f"GOP registration {mean(regs):.2f}%, Bush vote {mean(votes):.2f}%"
        )

    # Center within position to fit parallel lines with separate intercepts.
    # Their common slope translates registration into predicted vote points.
    regs_centered, votes_centered = [], []
    for position in (1, 7):
        for reg, vote in shares[position]:
            regs_centered.append(reg - reg_means[position])
            votes_centered.append(vote - vote_means[position])
    slope = linear_regression(regs_centered, votes_centered).slope
    reg_gap = reg_means[1] - reg_means[7]
    vote_gap = vote_means[1] - vote_means[7]
    regs, votes = zip(*(pair for group in shares.values() for pair in group))
    corr = correlation(regs, votes)
    adjusted = vote_gap - slope * reg_gap
    print(f"All-district registration/vote correlation: {corr:.4f}")
    print(f"First minus seventh: GOP {reg_gap:.2f}, Bush {vote_gap:.2f} pp")
    print(f"Registration slope in the 22 endpoint districts: {slope:.4f}")
    print(f"Registration-adjusted first-minus-seventh gap: {adjusted:.2f} pp")


if __name__ == "__main__":
    main()
