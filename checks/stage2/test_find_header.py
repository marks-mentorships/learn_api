from checks.helpers import answers, one_by_one


def test_every_header_is_found():
    found = {question: answer.rstrip(": ") for question, answer in answers("stage2/find_header.txt").items()}
    one_by_one(found, [
        ("User-Agent", "Which line that starts with > holds the word curl?"),
        ("Host", "Which line that starts with > holds 127.0.0.1:8400?"),
        ("Content-Type", "Which line that starts with < holds the word json?"),
        ("Content-Length", "Which line that starts with < holds a number of characters?"),
    ])
