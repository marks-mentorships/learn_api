import secrets

from checks.helpers import EXERCISES, ask, practice_api, run_script


def test_the_key_is_not_in_the_file():
    commands = [line for line in (EXERCISES / "stage2/send_key.sh").read_text().splitlines() if not line.lstrip().startswith("#")]
    ask("practice-key" not in "\n".join(commands), "The file holds the key itself. Who can read it after you push the file to GitHub?")


def test_the_payouts_come_back():
    key = secrets.token_hex(8)  # a new key every time, so only the variable can be right
    with practice_api(key=key) as server:
        entry = run_script("stage2/send_key.sh", server, HOMESTAY_KEY=key)[-1]
    sent = entry["headers"].get("Authorization")
    ask(entry["path"] == "/payouts", f"The server got {entry['path']}. Where do the payouts live?")
    ask(sent, "The server got no Authorization header, so it answered 401. Which option of curl adds a header?")
    ask("HOMESTAY_KEY" not in sent, "The server got the name of the variable, not the key. Which quotes let your shell fill in a variable?")
    ask(sent.startswith("Bearer "), "The header arrived, but the server still does not know you. Which word stands before the key?")
    ask(entry["status"] == 200, "The header looks right, but the key is wrong. Do you use $HOMESTAY_KEY, and nothing around it?")
