from shopping import read_list, save_list


def test_list_comes_back(tmp_path):
    path = tmp_path / "shopping.txt"
    save_list(["bread", "jalapeño"], path)
    assert read_list(path) == ["bread", "jalapeño"]


def test_no_file_is_an_empty_list(tmp_path):
    assert read_list(tmp_path / "shopping.txt") == []
