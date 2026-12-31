from checks.helpers import answers, one_by_one


def test_every_part_has_its_name():
    found = answers("stage1/label_address.txt")
    one_by_one(found, [
        ({"https", "https://"}, "What stands before the two slashes?"),
        ("api.homestay.example", "Which part names the computer, without a / in front or behind?"),
        ("443", "Nobody wrote it down, so the client uses the usual one. Is it the same for http and https?"),
        ("/bookings/12", "Where does the path begin, and which sign ends it?"),
        ({"lang=vi", "?lang=vi"}, "Which sign starts the query?"),
    ])
