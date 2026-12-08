import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from graus_sep import SixDegreesCalculator  # noqa: E402


def write_page(folder, title, links):
    anchors = "".join(f'<a href="/wiki/{name.replace(" ", "_")}">{name}</a> ' for name in links)
    html = f"""<html><body>
    <h1><span class="mw-page-title-main">{title}</span></h1>
    <div id="mw-content-text"><p>{anchors}</p>
    <a href="/wiki/Brasil">Brasil</a> <a href="/wiki/Categoria:Teste">categoria</a></div>
    </body></html>"""
    (folder / f"{title.replace(' ', '_')}.html").write_text(html, encoding="utf-8")


@pytest.fixture
def calculator(tmp_path):
    # Ana -> Bruno -> Carla -> Elisa, Diego has no links at all
    write_page(tmp_path, "Ana Souza", ["Bruno Lima"])
    write_page(tmp_path, "Bruno Lima", ["Carla Dias", "Ana Souza"])
    write_page(tmp_path, "Carla Dias", ["Elisa Prado"])
    write_page(tmp_path, "Elisa Prado", [])
    write_page(tmp_path, "Diego Rocha", [])
    return SixDegreesCalculator(pages_directory=str(tmp_path))


def test_graph_only_keeps_links_to_people_in_the_collection(calculator):
    assert calculator.person_graph["ana souza"] == {"bruno lima"}
    assert calculator.person_graph["bruno lima"] == {"carla dias", "ana souza"}
    assert "brasil" not in calculator.person_graph["ana souza"]


def test_shortest_path_follows_the_links(calculator):
    assert calculator.bfs_shortest_path("ana souza", "elisa prado") == [
        "ana souza", "bruno lima", "carla dias", "elisa prado"
    ]


def test_direct_link_is_one_degree(calculator):
    assert calculator.bfs_shortest_path("ana souza", "bruno lima") == ["ana souza", "bruno lima"]


def test_same_person_is_zero_degrees(calculator):
    assert calculator.bfs_shortest_path("ana souza", "ana souza") == ["ana souza"]


def test_unreachable_person_returns_none(calculator):
    assert calculator.bfs_shortest_path("ana souza", "diego rocha") is None


def test_links_are_directed(calculator):
    assert calculator.bfs_shortest_path("elisa prado", "ana souza") is None


def test_sanitize_name_handles_case_accents_and_url_encoding(calculator):
    assert calculator.sanitize_name("  José  da Silva! ") == "josé da silva"
    assert calculator.sanitize_name("Jos%C3%A9_Silva".replace("_", " ")) == "josé silva"
