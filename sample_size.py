"""Sample size for a survey of a finite population. Standard library only."""
import csv
import math
from statistics import NormalDist


def z_value(confidence=0.95):
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between 0 and 1, for example 0.95")
    return NormalDist().inv_cdf(0.5 + confidence / 2)


def _ceil(x):
    """Round up, but do not turn 100.00000000001 into 101."""
    return math.ceil(x - 1e-9)


def _finite(n0, population):
    if population is None:
        return _ceil(n0)
    if population < 1:
        raise ValueError("population must be at least 1")
    return min(population, _ceil(n0 / (1 + (n0 - 1) / population)))


def cochran(population=None, margin=0.05, confidence=0.95, p=0.5):
    """People needed to estimate a share p within +/- margin (Cochran)."""
    if not 0 < margin < 1 or not 0 < p < 1:
        raise ValueError("margin and p must be between 0 and 1")
    return _finite(z_value(confidence) ** 2 * p * (1 - p) / margin**2, population)


def for_mean(sd, margin, population=None, confidence=0.95):
    """People needed to estimate a mean within +/- margin, same unit as sd."""
    if sd <= 0 or margin <= 0:
        raise ValueError("sd and margin must be positive")
    return _finite((z_value(confidence) * sd / margin) ** 2, population)


def krejcie_morgan(population):
    """Formula behind the Krejcie and Morgan (1970) table, rounded to nearest."""
    a = 3.841 * 0.25
    return math.floor(a * population / (0.05**2 * (population - 1) + a) + 0.5)


def margin_of_error(n, population=None, confidence=0.95, p=0.5):
    """Margin you really get with n answers."""
    fpc = 1 if population is None else (population - n) / (population - 1)
    return z_value(confidence) * math.sqrt(p * (1 - p) / n * fpc)


def invitations(n, response_rate):
    """How many people to invite. This does not repair non-response bias."""
    if not 0 < response_rate <= 1:
        raise ValueError("response_rate must be above 0 and at most 1")
    return _ceil(n / response_rate)


def allocate(n, strata):
    """Split n over groups in proportion to their size (largest remainder)."""
    total = sum(strata.values())
    if n > total:
        raise ValueError("n is larger than the population")
    share = {k: n * size / total for k, size in strata.items()}
    out = {k: math.floor(v) for k, v in share.items()}
    rest = sorted(strata, key=lambda k: share[k] - out[k], reverse=True)
    for k in rest[: n - sum(out.values())]:
        out[k] += 1
    return out


def coverage(n, population, yes, margin=0.05):
    """Exact chance that a random sample of n lands within +/- margin.

    `yes` people out of `population` would answer yes (hypergeometric).
    """
    true = yes / population
    hits = sum(
        math.comb(yes, k) * math.comb(population - yes, n - k)
        for k in range(max(0, n - population + yes), min(n, yes) + 1)
        if abs(k / n - true) <= margin + 1e-12
    )
    return hits / math.comb(population, n)


POPULATIONS = [50, 100, 200, 300, 500, 1000, 2000, 5000, 10000, 100000]


def table():
    rows = [["population", "margin_3", "margin_5", "margin_7", "margin_10", "krejcie_morgan"]]
    for size in POPULATIONS:
        rows.append(
            [size]
            + [cochran(size, m) for m in (0.03, 0.05, 0.07, 0.10)]
            + [krejcie_morgan(size)]
        )
    return rows


if __name__ == "__main__":
    rows = table()
    with open("table.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)
    for row in rows:
        print("".join(f"{str(x):>15}" for x in row))
