from pictures import is_png


def test_a_png_picture_is_recognized(tmp_path):
    path = tmp_path / "cat.png"
    path.write_bytes(b"\x89PNG\r\n\x1a\n")
    assert is_png(path)


def test_a_text_named_png_is_not(tmp_path):
    path = tmp_path / "cat.png"
    path.write_text("not a picture", encoding="utf-8")
    assert not is_png(path)


def test_an_empty_file_is_not(tmp_path):
    path = tmp_path / "cat.png"
    path.write_bytes(b"")
    assert not is_png(path)
