import secrets

from checks.helpers import EXERCISES, ask, practice_api, run_script


def test_the_payouts_come_back_and_the_key_stays_secret():
    ask("practice-key" not in (EXERCISES / "stage2/send_key.sh").read_text(encoding="utf-8"), "The file holds the key itself. Who can read it after you push the file to GitHub?")
    key = secrets.token_hex(8)  # a new key every time, so only the variable can be right
    with practice_api(key=key) as server:
        entry = run_script("stage2/send_key.sh", server, HOMESTAY_KEY=key)[-1]
    sent = next((value for name, value in entry["headers"].items() if name.lower() == "authorization"), None)
    ask(entry["path"] == "/payouts", f"The server got {entry['path']}. Where do the payouts live?")
    ask(sent, "The server got no Authorization header, so it answered 401. Which option of curl adds a header?")
    ask("HOMESTAY_KEY" not in sent, "The server got the name of the variable, not the key. Which quotes let your shell fill in a variable?")
    ask(sent.lower().startswith("bearer "), "The header arrived, but the server still does not know you. Which word goes before the key?")
    ask(entry["status"] == 200, "The header looks right, but the key is wrong. Do you use $HOMESTAY_KEY, and nothing around it?")
