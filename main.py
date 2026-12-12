"""A dog reviews the human it lives with, Yelp-style, in one line."""

RATING = "★★★☆☆"
COMPLAINT = (
    "He watches me nap through a camera, and at lunch his voice "
    "comes out of the bookshelf: 'good boy.'"
)
VERDICT = "Heavy surveillance, excellent chicken at six. Would be monitored again."

REVIEW = f"{RATING} {COMPLAINT} {VERDICT}"


def main() -> None:
    assert 1 <= len(REVIEW) <= 199
    assert "\n" not in REVIEW
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
