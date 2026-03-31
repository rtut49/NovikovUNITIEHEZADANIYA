import unittest
from library import Library


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.lib = Library()

    #Тесты для add_book
    def test_add_book_success(self):
        self.lib.add_book("1984", "George Orwell", "12345")
        books = self.lib.list_books()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0]["title"], "1984")
        self.assertEqual(books[0]["author"], "George Orwell")
        self.assertEqual(books[0]["isbn"], "12345")

    def test_add_book_empty_title_raises_error(self):
        with self.assertRaises(ValueError):
            self.lib.add_book("", "Author", "111")

    def test_add_book_empty_author_raises_error(self):
        with self.assertRaises(ValueError):
            self.lib.add_book("Title", "", "222")

    def test_add_book_empty_isbn_raises_error(self):
        with self.assertRaises(ValueError):
            self.lib.add_book("Title", "Author", "")

    def test_add_book_none_title_raises_error(self):
        with self.assertRaises(ValueError):
            self.lib.add_book(None, "Author", "333")

    def test_add_book_none_author_raises_error(self):
        with self.assertRaises(ValueError):
            self.lib.add_book("Title", None, "444")

    def test_add_book_none_isbn_raises_error(self):
        with self.assertRaises(ValueError):
            self.lib.add_book("Title", "Author", None)

    def test_add_duplicate_isbn_raises_error(self):
        self.lib.add_book("Book1", "Author1", "999")
        with self.assertRaises(ValueError):
            self.lib.add_book("Book2", "Author2", "999")

    def test_add_book_appears_in_list(self):
        self.lib.add_book("Python Crash Course", "Eric Matthes", "777")
        self.assertIn(
            {"title": "Python Crash Course", "author": "Eric Matthes", "isbn": "777"},
            self.lib.list_books()
        )

    def test_add_book_with_spaces_in_fields(self):
        self.lib.add_book("   ", "   ", "   ")
        books = self.lib.list_books()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0]["title"], "   ")
        self.assertEqual(books[0]["author"], "   ")
        self.assertEqual(books[0]["isbn"], "   ")

    #Тесты для remove_book
    def test_remove_book_success(self):
        self.lib.add_book("The Hobbit", "Tolkien", "1111")
        self.lib.remove_book("1111")
        self.assertEqual(len(self.lib.list_books()), 0)

    def test_remove_nonexistent_book_raises_error(self):
        with self.assertRaises(ValueError):
            self.lib.remove_book("no_such_isbn")

    def test_remove_book_disappears_from_list(self):
        self.lib.add_book("Dune", "Herbert", "2222")
        self.lib.remove_book("2222")
        books = self.lib.list_books()
        self.assertNotIn(
            {"title": "Dune", "author": "Herbert", "isbn": "2222"},
            books
        )

    #Тесты для find_book_by_title
    def test_find_book_by_title_exact_match(self):
        self.lib.add_book("Foundation", "Asimov", "3333")
        found = self.lib.find_book_by_title("Foundation")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["author"], "Asimov")

    def test_find_book_by_title_multiple_books(self):
        self.lib.add_book("Clean Code", "Robert Martin", "4444")
        self.lib.add_book("Clean Code", "Another Author", "5555")
        found = self.lib.find_book_by_title("Clean Code")
        self.assertEqual(len(found), 2)
        titles = [book["author"] for book in found]
        self.assertIn("Robert Martin", titles)
        self.assertIn("Another Author", titles)

    def test_find_book_by_title_nonexistent_returns_empty_list(self):
        found = self.lib.find_book_by_title("No Such Book")
        self.assertEqual(found, [])

    def test_find_book_by_title_case_sensitive(self):
        self.lib.add_book("Python", "Guido", "6666")
        found_lower = self.lib.find_book_by_title("python")
        self.assertEqual(found_lower, [])

    # Тесты для list_books
    def test_list_books_returns_copy_not_original(self):
        self.lib.add_book("Copy Test", "Author", "7777")
        books_copy = self.lib.list_books()
        books_copy.append({"title": "Fake", "author": "Fake", "isbn": "fake"})
        self.assertEqual(len(self.lib.list_books()), 1)  # внутри не изменилось

    def test_list_books_preserves_order(self):
        self.lib.add_book("First", "Author A", "111")
        self.lib.add_book("Second", "Author B", "222")
        self.lib.add_book("Third", "Author C", "333")
        books = self.lib.list_books()
        self.assertEqual(books[0]["title"], "First")
        self.assertEqual(books[1]["title"], "Second")
        self.assertEqual(books[2]["title"], "Third")

    #Дополнительно: тип ISBN (строка vs число)
    def test_isbn_type_matters_string_vs_int(self):
        self.lib.add_book("Book A", "Author A", "123")
        with self.assertRaises(ValueError):
            self.lib.add_book("Book B", "Author B", 123)

    def test_remove_book_with_isbn_as_int_not_found(self):
        self.lib.add_book("Title", "Author", "9999")
        with self.assertRaises(ValueError):
            self.lib.remove_book(9999) 


if __name__ == "__main__":
    unittest.main()