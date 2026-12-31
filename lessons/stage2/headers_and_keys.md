# The lines you did not write

## From memory

> **Question:** One status code means "I do not know who you are". Which one?

Write the number down. You will meet it on this page.

## What curl writes for you

> **Question:** You type one address, and nothing else. What else could the server want to know about you and your request?

The option `-v` (verbose) shows the first line and the headers of both messages:

```bash
curl -v http://127.0.0.1:8400/listings/4
```

<details markdown="1">
<summary>Compare</summary>

```text
> GET /listings/4 HTTP/1.1
> Host: 127.0.0.1:8400
> User-Agent: curl/8.7.1
> Accept: */*
> 
< HTTP/1.1 200 OK
< Server: practice-api
< Date: Thu, 31 Dec 2026 17:15:04 GMT
< Content-Type: application/json
< Content-Length: 95
< 
{"id": 4, "name": "River Room 4", "city": "Hue", "type": "room", "price": 570000, "guests": 2}
```

A line with `>` went to the server. A line with `<` came back. You also see lines with `*`. Those are curl's own notes, and this page leaves them out.

You wrote none of these lines. curl did, and the server did.

</details>

A **header** is one line with a name, a colon and a value. It says something about the message, like the writing on an envelope. The body is the letter inside.

`Accept: */*`, for example, means "I take any format". The next exercise asks you what four of the others mean.

## Write one yourself

`-H` adds a header.

> **Question:** You invent a header that no server has ever heard of. Will this one complain?

```bash
curl -i -H "X-Homework: done" http://127.0.0.1:8400/listings/4
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 200 OK
Server: practice-api
Date: Thu, 31 Dec 2026 17:15:04 GMT
Content-Type: application/json
Content-Length: 95

{"id": 4, "name": "River Room 4", "city": "Hue", "type": "room", "price": 570000, "guests": 2}
```

It does not complain. A server reads the headers it knows, and ignores the rest.

</details>

Did the header arrive at all? The practice API writes down every request it gets. Look at the last one:

```bash
tail -1 workspace/homestay.jsonl
```

<details markdown="1">
<summary>Compare</summary>

```text
{"method": "GET", "path": "/listings/4", "query": {}, "headers": {"Host": "127.0.0.1:8400", "User-Agent": "curl/8.7.1", "Accept": "*/*", "X-Homework": "done"}, "body": "", "status": 200, "answer": {"id": 4, "name": "River Room 4", "city": "Hue", "type": "room", "price": 570000, "guests": 2}}
```

There it is, between the others: `X-Homework`.

</details>

Remember this: anybody can write anything into a header.

## Who are you?

> **Question:** `/payouts` shows how much money every owner gets. Would the header `I-Am: An` be enough to open it?

Ask without any header first:

```bash
curl -i http://127.0.0.1:8400/payouts
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 401 Unauthorized
Server: practice-api
Date: Thu, 31 Dec 2026 17:15:04 GMT
WWW-Authenticate: Bearer
Content-Type: application/json
Content-Length: 83

{"error": "I do not know who you are. Send your key in the Authorization header."}
```

A name would not help, because anybody can write a name. The server wants something that only you have.

And there is the code from the start of this page: 401.

</details>

## Your key

What the server wants is a **key**: a long secret text that the owner of the API gives to you, and to nobody else. It travels in a header. This is the usual form:

```
Authorization: Bearer <your key>
```

A bearer is somebody who carries something. The line says: "Whoever carries this key may come in."

![A request without a key stops at the door of the payouts. A request with a key gets in](../../images/stage2/headers_and_keys/01_key_in_a_header.png)

Other APIs use a header with another name, such as `X-Api-Key: <your key>`. The documentation says which one.

## Where a key must not be

> **Question:** You put a key in a file and push the file to GitHub. An hour later you delete the key. Is it secret again?

<details markdown="1">
<summary>Compare</summary>

No. Git keeps the old version, and there are programs that search GitHub for keys all day. A key that was public for a minute is not a secret any more. Ask the owner for a new one, and have the old one switched off.

</details>

The address is a bad place too. Servers write the addresses they get into their logs.

Send a key only to an address that starts with `https`. With `http`, everybody between you and the server can read it. The practice API uses `http`, but its requests never leave your computer.

So keep the key in a **variable** of your shell. Your file then holds only the name of the variable.

> **Question:** The last two lines below differ only in their quotes. What will each one print?

```bash
export CITY=Hue
echo "I live in $CITY"
echo 'I live in $CITY'
```

<details markdown="1">
<summary>Compare</summary>

```text
I live in Hue
I live in $CITY
```

In double quotes, your shell replaces the name with the value. In single quotes, it changes nothing.

</details>

`export` makes a variable for this tab, and for the programs you start in it. When you close the tab, the variable is gone.

## Set your key

Your key for the practice API is `practice-key`. Type this in your own tab, and never into a file:

```
export HOMESTAY_KEY=practice-key
```

This key is not a real secret. A real one needs more care, because your shell remembers every line that you type. Let the shell ask for the key instead:

1. Type `read -rs SHOP_KEY`, and press Enter.
2. Paste the key, and press Enter. You see nothing while you do it.
3. Type `export SHOP_KEY`.

## Common mistakes

- The header holds the key, but the word `Bearer` is missing.
- You set the variable in one tab and send the request in another one.
- Single quotes around the header. The server then gets the name of the variable, and not the key.
- You send somebody the output of `curl -v`. Your key is in it.

Press `n` and do the exercise.
