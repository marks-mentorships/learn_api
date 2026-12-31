# The number in the answer

Linh sends a request for listing 99 and writes to Tuan: "The API is down! I get a 404."

> **Question:** Is the API down?

Send the same request, and look at the server's tab too:

```bash
curl -i http://127.0.0.1:8400/listings/99
```

## What came back

```text
HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 16:20:57 GMT
Content-Type: application/json
Content-Length: 41

{"error": "There is no 99 in listings."}
```

A server that is down says nothing at all. This one answered at once. It understood the request, looked for listing 99, and found none. The API works. The address is wrong.

Now see what "down" looks like. Stop the server in its tab with **Ctrl + C**, and send the request again:

```
curl: (7) Failed to connect to 127.0.0.1 port 8400 after 0 ms: Couldn't connect to server
```

There is no status code, because nobody answered. This line comes from curl itself. Its last words can differ on your computer. Start the server again with `api-learn serve`.

## The first digit

> **Question:** You get an answer with an error. What do you want to know first?

Most people say: "Is it my mistake, or theirs?" The first digit tells you.

| Code | What happened | Whose turn is it? |
| --- | --- | --- |
| **2xx** | It worked | Nobody's. You are done |
| **4xx** | The request is wrong | Yours. Change the request |
| **5xx** | The server failed | The owner's. Wait, or tell them |

There is also **3xx**: "look at this other address". A browser goes there by itself. curl does it when you add `-L`.

![Three answers: 200 means done, 404 means change your request, 500 means the server must be repaired](../../images/stage0/status_codes/01_whose_turn.png)

## The codes you will meet

You do not have to learn this table. Read the first digit, then read the body of the answer.

| Code | Name | In plain words |
| --- | --- | --- |
| 200 | OK | Here it is |
| 201 | Created | Something new exists now |
| 204 | No Content | It worked, and there is nothing to show |
| 400 | Bad Request | I do not understand your request |
| 401 | Unauthorized | I do not know who you are |
| 403 | Forbidden | I know who you are, and you may not do this |
| 404 | Not Found | There is nothing at this address |
| 405 | Method Not Allowed | The address is fine, but you cannot do that here |
| 429 | Too Many Requests | Slow down |
| 500 | Internal Server Error | Something broke on my side |
| 503 | Service Unavailable | I am too busy, or I am being repaired |

## Two cases

> **Question:** The server runs, and the path has the right form. You ask for `/listings/three`. Which first digit do you expect?

```bash
curl -i http://127.0.0.1:8400/listings/three
```

```text
HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 16:20:57 GMT
Content-Type: application/json
Content-Length: 44

{"error": "There is no three in listings."}
```

It is your turn: the request names a listing that does not exist. The body says so in words. Many APIs explain their errors like this. Always read that line.

> **Question:** You get a 500, and you send exactly the same request again. Can that help? And after a 404?

After a 500 it can help. The server may be fine again in a minute, and your request was never the problem. After a 404 it cannot. The same wrong question gets the same answer.

## Common mistakes

- You see an error in the body, but you never look at the code. Add `-i`.
- You repeat a request that got a 4xx, and hope. Change something first.
- You mix up 401 and 403. With 401 the server asks "Who are you?" With 403 it knows, and still says no.

Press `n` and do the exercise.
