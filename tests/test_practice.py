"""The practice server, the endpoint lists and the skill map: the parts that every exercise needs."""

from importlib import import_module
from pathlib import Path

import pytest
import yaml

from checks import helpers
from checks.helpers import call, practice_api
from cli.skill_map import levels, render
from practice.server import DesignError, read_design

ROOT = Path(__file__).resolve().parent.parent
MAI = {"listing_id": 5, "guest": "Mai", "check_in": "2027-08-01", "nights": 2}


def test_the_four_calls():
    with practice_api() as server:
        assert call(server, "GET", "/listings/3")[1]["name"] == "Lantern Room 3"
        status, made = call(server, "POST", "/bookings", {**MAI, "id": 1})
        assert (status, made["id"]) == (201, 58)  # the server hands out the ids
        assert call(server, "PUT", "/bookings/58", {**MAI, "nights": 6})[1]["nights"] == 6
        assert call(server, "DELETE", "/bookings/58") == (204, None)
        assert call(server, "DELETE", "/bookings/58")[0] == 404


@pytest.mark.parametrize("change, words", [
    ({"nights": "2"}, "nights must be a number"), ({"nights": True}, "nights must be a number"),
    ({"guest": " "}, "guest must be text"), ({"check_in": "1 August"}, "a date like"),
    ({"check_in": "2027-02-30"}, "a date like"), ({"listing_id": 50}, "there is no 50 in listings"),
])
def test_a_wrong_body_is_refused(change, words):
    with practice_api() as server:
        status, body = call(server, "POST", "/bookings", {**MAI, **change})
        assert status == 400 and words in body["error"]
        assert len(server.tables["bookings"]) == 57


def test_refusals():
    with practice_api() as server:
        assert call(server, "GET", "/nothing")[0] == 404
        assert call(server, "DELETE", "/listings/3")[0] == 405
        assert call(server, "GET", "/payouts")[0] == 401
        assert call(server, "GET", "/payouts", key="practice-key")[0] == 200
        assert call(server, "GET", "/report")[0] == 500
        assert call(server, "GET", "/bookings?page=zero")[0] == 400
        assert "does not hold a number" in call(server, "GET", "/bookings?min_check_in=20270701")[1]["error"]
        assert "does not take put" in call(server, "put", "/bookings/12", MAI)[1]["error"]  # methods have capital letters
        assert server.answer("GET", "/payouts", {}, {"Authorization": "bearer practice-key"}, "")[0] == 200


def test_a_body_cannot_steer_the_terminal(capsys):
    with practice_api(show=True) as server:
        call(server, "POST", "/bookings", {"guest": "x"})
        server.answer = lambda *_: (200, {}, {})
        helpers.urllib.request.urlopen(f"http://127.0.0.1:{server.port}/", data=b"\x1b]0;owned\x07").close()
    printed = capsys.readouterr().out
    assert "\x1b" not in printed and "\\x1b]0;owned" in printed


@pytest.mark.parametrize("name", [str(p.relative_to(ROOT / "solutions").with_suffix("")) for p in sorted((ROOT / "solutions").rglob("*.txt"))
                                  if "->" in p.read_text(encoding="utf-8") and p.stem not in ("placement", "postman_get", "postman_post", "final_postman")])
def test_every_wrong_line_gets_one_whole_question(name, monkeypatch):
    """The engine cuts a message at 200 characters. The question is at the end, so it must fit."""
    stage, item = name.split("/")
    check = import_module(f"checks.{stage}.test_{item}")
    run = next(getattr(check, test) for test in dir(check) if test.startswith("test_"))
    monkeypatch.setattr(helpers, "EXERCISES", ROOT / "solutions")
    right = helpers.answers(f"{name}.txt")
    for question in right:
        monkeypatch.setattr(check, "answers", lambda _: {**right, question: "GET /something/else"})
        with pytest.raises(pytest.fail.Exception) as failure:
            run()
        assert question[:70] in failure.value.msg and failure.value.msg.endswith("?") and len(failure.value.msg) <= 200, failure.value.msg


def test_filters_and_pages():
    with practice_api() as server:
        assert [r["id"] for r in call(server, "GET", "/listings?city=hue&max_price=800000")[1]["data"]] == [4]
        assert call(server, "GET", "/listings?town=Hue")[1]["total"] == 12  # an unknown filter is ignored
        last = call(server, "GET", "/bookings?page=3")[1]
        assert (len(last["data"]), last["next_page"]) == (17, None)


def test_a_path_inside_another_one():
    with practice_api(str(ROOT / "practice/homestay.txt")) as server:
        server.design = read_design("GET /listings/{listing_id}/bookings 200\nPOST /listings/{listing_id}/bookings 201")
        assert {row["listing_id"] for row in call(server, "GET", "/listings/3/bookings")[1]["data"]} == {3}
        assert call(server, "POST", "/listings/3/bookings", {"guest": "Mai"})[1]["listing_id"] == 3


@pytest.mark.parametrize("line, words", [
    ("GET /cities", "2 of the 3 parts"), ("FETCH /cities 200", "four calls"), ("GET cities 200", "starts with /"),
    ("GET /{id} 200", "names a thing"), ("GET /cities?name=Hue 200", "holds a ?"), ("GET /cities ok", "not a status code"),
    ("POST /cities 201 name", "not `key` or a body field"), ("# nothing", "no endpoint yet"),
])
def test_a_broken_list_is_explained(line, words):
    with pytest.raises(DesignError, match=words.replace("?", r"\?")):
        read_design(line)


def test_skill_map_levels(tmp_path, monkeypatch):
    stages = yaml.safe_load((ROOT / "curriculum.yaml").read_text())["stages"]
    first = {i["id"] for i in stages[0]["items"] if i["type"] == "exercise"}
    final = {i["id"] for i in stages[-1]["items"] if i.get("proves")}
    everything = {i["id"] for s in stages for i in s["items"]}
    assert set(levels(ROOT, set()).values()) == {0}
    assert levels(ROOT, first)["stage_0_requests"] == 4         # a full stage
    assert levels(ROOT, final)["stage_0_requests"] == 4         # only the final
    assert set(levels(ROOT, everything).values()) == {5}
    monkeypatch.setenv("STATE_DIR", str(tmp_path))
    assert "0/5  <- you are here" not in render(ROOT)           # no progress yet
    (tmp_path / "progress.txt").write_text("first_request\nverified:placement\n")
    assert "Requests and answers        ██░░░░░░░░  1/5  <- you are here" in render(ROOT)
