from checks.helpers import answers, call, one_by_one, practice_api


WHY = {
    "GET /listings/12": "How many listings does the API have?",
    "GET /listings/13": "What is the highest id in /listings?",
    "GET /listing/12": "Read the path letter by letter. Is that the word the API uses?",
    "GET /bookings?page=zero": "The path exists and the server is fine. So whose mistake is it?",
    "GET /payouts": "This is money. What does the server want to know first?",
    "GET /report": "This request is correct. So on which side is the problem?",
}


def test_your_guesses_match_the_server():
    found = answers("stage0/predict_status.txt")
    with practice_api() as server:
        one_by_one(found, [(str(call(server, *request.split())[0]), why) for request, why in WHY.items()])
