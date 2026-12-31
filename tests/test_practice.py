"""The practice server, the endpoint lists and the skill map: the parts that every exercise stands on."""

from pathlib import Path

import pytest
import yaml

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
