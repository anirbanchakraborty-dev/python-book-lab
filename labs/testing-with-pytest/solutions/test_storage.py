from datetime import date

import pytest

from errors import CatalogDamaged
from library import Library
from models import Book, Member
from storage import load, save


def test_library_comes_back_from_its_file(tmp_path):
    library = Library()
    library.add_book(Book("B1", "The Harbor", "Mei Lin"))
    library.add_member(Member("M1", "Anna Berg"))
    library.lend("B1", "M1", date(2027, 3, 1))
    save(library, tmp_path / "catalog.json")
    assert load(tmp_path / "catalog.json") == library


def test_no_file_is_an_empty_library(tmp_path):
    assert load(tmp_path / "catalog.json") == Library()


@pytest.mark.parametrize("text", ["", "{", "{}", '{"members": [], "books": [{}]}'])
def test_damaged_file_is_refused(tmp_path, text):
    path = tmp_path / "catalog.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(CatalogDamaged):
        load(path)
    assert path.read_text(encoding="utf-8") == text
