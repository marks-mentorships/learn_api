# The number in the answer

Linh sends a request for listing 99 and writes to Tuan: "The API is down! I get a 404."

> **Question:** Is the API down?

Send the same request, and look at the server's tab too:

```bash
curl -i http://127.0.0.1:8400/listings/99
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 17:15:03 GMT
Content-Type: application/json
Content-Length: 41

{"error": "There is no 99 in listings."}
```

No. A server that is down says nothing at all. This one answered at once. It understood the request, looked for listing 99, and found none. The API works. The address is wrong.

</details>

## What "down" looks like

Stop the server in its tab with **Ctrl + C**.

> **Question:** You send the same request again. Which status code will you see now?

<details markdown="1">
<summary>Compare</summary>

None. Nobody answered, so there is no status code. This line comes from curl itself:

```
curl: (7) Failed to connect to 127.0.0.1 port 8400 after 0 ms: Couldn't connect to server
```

Its last words can differ on your computer.

</details>

Start the server again with `api-learn serve`.

## An answer with an error

> **Question:** You get an answer with an error. What do you want to know first?

<details markdown="1">
<summary>Compare</summary>

Most people say: "Is it my mistake, or theirs?" The status code tells you.

</details>

## The first digit

The first digit of the status code says whose turn it is:

| Code | What happened | Whose turn is it? |
| --- | --- | --- |
| **2xx** | It worked | Nobody's. You are done |
| **4xx** | The request is wrong | Yours. Change the request |
| **5xx** | The server failed | The owner's. Wait, or tell them |

One code is special: **429** means that you asked too often. Then wait, and send the same request again.

There is also **3xx**: "look at this other address". A browser goes there by itself. curl does it when you add `-L`.

![Three answers: 200 means done, 404 means change your request, 500 means the server must be repaired](../../images/stage0/status_codes/01_whose_turn.png)

## The codes you will meet

You do not have to learn this table. Read the first digit, then read the body of the answer.

| Code | Name | In plain words |
| --- | --- | --- |
| 200 | OK | Here it is |
| 201 | Created | Something new exists now |
| 204 | No Content | It worked, and there is nothing to show |
| 400 | Bad Request | Something in your request is wrong |
| 401 | Unauthorized | I do not know who you are |
| 403 | Forbidden | I understand you, and you may not do this |
| 404 | Not Found | There is nothing at this address |
| 405 | Method Not Allowed | The address is fine, but you cannot do that here |
| 429 | Too Many Requests | Slow down |
| 500 | Internal Server Error | Something broke on my side |
| 503 | Service Unavailable | I am too busy, or I am being repaired |

## Two cases

> **Question:** The server runs, and you ask for `/listings/three`. Which first digit do you expect?

```bash
curl -i http://127.0.0.1:8400/listings/three
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 17:15:03 GMT
Content-Type: application/json
Content-Length: 44

{"error": "There is no three in listings."}
```

A 4: it is your turn. The request names a listing that does not exist. The body says so in words. Many APIs explain their errors like this. Always read that line.

</details>

> **Question:** You get a 500, and you send exactly the same request again. Can that help? And after a 404?

<details markdown="1">
<summary>Compare</summary>

After a 500 it can help. The server may be fine again in a minute. Be careful with a request that makes something new: Stage 6 shows why.

After a 404 it rarely helps. The same question gets the same answer, until somebody adds what you asked for.

</details>

## Common mistakes

- You see an error in the body, but you never look at the code. Add `-i`.
- You repeat a request that got a 4xx, and hope. Change something first.
- You mix up 401 and 403. With 401 the server asks "Who are you?" With 403 the answer is no, and the same key will not change that.

Press `n` and do the exercise.
