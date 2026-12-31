from database import get_connection


def fetch_books():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            b.id,
            b.title,
            b.author,
            b.publisher,
            b.year,
            b.isbn,
            b.summary,
            GROUP_CONCAT(c.name SEPARATOR ', ') AS categories
        FROM books b
        LEFT JOIN bookcategories bc
            ON b.id = bc.bookId
        LEFT JOIN categories c
            ON bc.categoryId = c.id
        GROUP BY
            b.id,
            b.title,
            b.author,
            b.publisher,
            b.year,
            b.isbn,
            b.summary
    """

    cursor.execute(query)
    books = cursor.fetchall()

    cursor.close()
    connection.close()

    return books


if __name__ == "__main__":
    books = fetch_books()

    print(f"Total books fetched: {len(books)}")

    for book in books[:5]:
        print("\n-------------------------")
        print("ID:", book["id"])
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Categories:", book["categories"])
        print("Summary:", book["summary"])

def fetch_books_by_ids(book_ids):

    if not book_ids:
        return []

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    placeholders = ", ".join(["%s"] * len(book_ids))

    query = f"""
        SELECT
            b.id,
            b.title,
            b.author,
            b.publisher,
            b.year,
            b.isbn,
            b.summary,
            GROUP_CONCAT(c.name SEPARATOR ', ') AS categories
        FROM books b
        LEFT JOIN bookcategories bc
            ON b.id = bc.bookId
        LEFT JOIN categories c
            ON bc.categoryId = c.id
        WHERE b.id IN ({placeholders})
        GROUP BY
            b.id,
            b.title,
            b.author,
            b.publisher,
            b.year,
            b.isbn,
            b.summary
    """

    try:
        cursor.execute(query, tuple(book_ids))
        books = cursor.fetchall()
        return books

    finally:
        cursor.close()
        connection.close()

def fetch_book_by_id(book_id):
    books = fetch_books_by_ids([book_id])

    if not books:
        return None

    return books[0]