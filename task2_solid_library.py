from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Iterable, Optional


@dataclass(frozen=True, slots=True)
class Book:
    title: str
    author: str
    year: int


class LibraryInterface(ABC):
    @abstractmethod
    def add_book(self, book: Book) -> None:
        raise NotImplementedError()

    @abstractmethod
    def remove_book_by_title(self, title: str) -> bool:
        raise NotImplementedError()

    @abstractmethod
    def list_books(self) -> Iterable[Book]:
        raise NotImplementedError()


class Library(LibraryInterface):
    def __init__(self) -> None:
        self._books: list[Book] = []

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def remove_book_by_title(self, title: str) -> bool:
        for i, book in enumerate(self._books):
            if book.title == title:
                self._books.pop(i)
                return True
        return False

    def list_books(self) -> Iterable[Book]:
        return tuple(self._books)


class LibraryManager:
    def __init__(self, library: LibraryInterface) -> None:
        self._library = library

    def add_book(self, title: str, author: str, year: str) -> None:
        parsed_year = self._parse_year(year)
        if parsed_year is None:
            logging.warning("Invalid year: %r. Book was not added.", year)
            return

        self._library.add_book(Book(title=title, author=author, year=parsed_year))
        logging.info("Book added: %s by %s (%s)", title, author, parsed_year)

    def remove_book(self, title: str) -> None:
        removed = self._library.remove_book_by_title(title)
        if removed:
            logging.info("Book removed: %s", title)
        else:
            logging.warning("Book not found: %s", title)

    def show_books(self) -> None:
        books = list(self._library.list_books())
        if not books:
            logging.info("Library is empty.")
            return

        for book in books:
            logging.info(
                "Title: %s, Author: %s, Year: %s", book.title, book.author, book.year
            )

    @staticmethod
    def _parse_year(raw: str) -> Optional[int]:
        raw = raw.strip()
        if not raw.isdigit():
            return None
        return int(raw)


def main() -> None:
    library: LibraryInterface = Library()
    manager = LibraryManager(library)

    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()

        match command:
            case "add":
                title = input("Enter book title: ").strip()
                author = input("Enter book author: ").strip()
                year = input("Enter book year: ").strip()
                manager.add_book(title, author, year)
            case "remove":
                title = input("Enter book title to remove: ").strip()
                manager.remove_book(title)
            case "show":
                manager.show_books()
            case "exit":
                break
            case _:
                logging.warning("Invalid command. Please try again.")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")
    main()
