def prepare_book_text(book):
    parts = [
        f"Title: {book['title']}",
        f"Author: {book['author']}"
    ]

    if book.get("publisher"):
        parts.append(f"Publisher: {book['publisher']}")

    if book.get("year"):
        parts.append(f"Year: {book['year']}")

    if book.get("categories"):
        parts.append(f"Categories: {book['categories']}")

    if book.get("summary"):
        parts.append(f"Summary: {book['summary']}")

    return ". ".join(parts)