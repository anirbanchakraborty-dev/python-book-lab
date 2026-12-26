"""Shows a form, takes what is sent, and keeps it in a list."""

from html import escape

from answering import Answering
from serving import serve

NOTES = []

FORM = """<form method="post" action="/notes">
<label>A note <input name="note"></label>
<button>Send</button>
</form>
"""


class Board(Answering):
    """A board of notes."""

    def do_GET(self):
        items = "".join(f"<li>{escape(note)}</li>\n" for note in NOTES)
        self.send_text(200, f"<h1>Notes</h1>\n<ul>\n{items}</ul>\n{FORM}")

    def do_POST(self):
        try:
            note = self.read_form().get("note", "").strip()
        except ValueError as error:
            self.send_text(400, f"<p>Refused: {error}.</p>\n")
            return
        if not note:
            self.send_text(400, f"<p>The note is empty.</p>\n{FORM}")
            return
        NOTES.append(note)
        self.send_to("/")


if __name__ == "__main__":
    serve(Board)
