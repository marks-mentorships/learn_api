# Where to go from here

## From memory, one last time

> **Question:** A friend asks you: "What happens when I press **Book** in an app?" Explain it in five sentences. Use these words: client, request, endpoint, body, status code.

Say it out loud. Then compare.

<details markdown="1">
<summary>Compare</summary>

"The app is the client. It sends a request to a server. The request goes to one endpoint, such as `POST /bookings`, and carries the facts of your booking in its body. The server checks them and stores the booking. Then it answers with a status code, and when that is 201, the app tells you that it worked."

Yours has other words. Did it say who starts, what travels, and how the app knows that it worked? Then you can explain an API.

</details>

## Look at your skill map

```bash
api-learn map
```

Is a skill below 4? Then an exercise of that stage is still open. `api-learn list` shows which one.

## Try a real API

This one needs the internet. GitHub answers a few questions without a key.

```
curl -i https://api.github.com/repos/marks-mentorships/learn_terminal
```

> **Question:** Before you send this: what is the protocol, the host, the path? What do you expect in the body?

Then read the headers of the answer too. One of them tells you how many requests you have left in this hour. Which one?

<details markdown="1">
<summary>Compare</summary>

The protocol is `https`, the host is `api.github.com`, and the path is `/repos/marks-mentorships/learn_terminal`. The body describes one repository, in JSON.

The header is `x-ratelimit-remaining`. Without a key, you have 60 requests in an hour. Did you get a 403 or a 429? Then you, or somebody else in your network, used them up. The body says so. Try again later.

</details>

Now open the [documentation of GitHub's API](https://docs.github.com/en/rest), and find the endpoint that lists the issues of a repository. You know how to read it.

## Your next course

- [learn_python](https://github.com/marks-mentorships/learn_python) teaches you to call an API from a program, and to collect all its pages.
- [learn_ingestion](https://github.com/marks-mentorships/learn_ingestion) loads the data of an API into a database every day, without gaps and without duplicates.

Do you want to build the server behind your own design? Look at [FastAPI](https://fastapi.tiangolo.com/). There, every endpoint is one small Python function.

A last quiz waits for you. It mixes everything.

Press `n` to move on.
