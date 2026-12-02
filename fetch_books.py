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