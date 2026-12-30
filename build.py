"""Puts experiments.html inside interface-source.html and writes interface.html."""
import json
import pathlib

here = pathlib.Path(__file__).resolve().parent
inner = json.dumps((here / "experiments.html").read_text(encoding="utf-8")).replace("</", "<\\/")
page = (here / "interface-source.html").read_text(encoding="utf-8").replace("@@EXP@@", inner)
(here / "interface.html").write_text(page, encoding="utf-8", newline="\n")
