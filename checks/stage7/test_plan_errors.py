from checks.helpers import answers, one_by_one


def test_every_case_has_its_code():
    one_by_one(answers("stage7/plan_errors.txt"), [
        ("201", "It worked, and something exists now that was not there before. Which code says both?"),
        ("204", "It worked, and the body is empty. Which code says both?"),
        ({"400", "422"}, "The server is fine and the path is right. Whose mistake is it, and in which part of the request?"),
        ("401", "The server does not know who is asking. Which code says that?"),
        ("403", "This time the server knows who is asking. So is it still a question of who you are?"),
        ("404", "The path has the right form, but nothing is there. Which code did you get for listing 99?"),
        ("405", "The path exists. What about this request does not fit it?"),
        ({"500", "502", "503", "504"}, "Can the client repair this? Which group of codes says that it cannot?"),
    ])
