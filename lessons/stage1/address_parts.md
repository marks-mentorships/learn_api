# Take an address apart

## From memory

> **Question:** curl shows only the body of an answer. Which option also shows the status code and the headers?

<details markdown="1">
<summary>Compare</summary>

`-i`. The first command on this page uses it.

</details>

## Read it like a letter

This request looks for homes in Hanoi with space for six guests:

```bash
curl -i 'http://127.0.0.1:8400/listings?city=Hanoi&min_guests=6'
```

> **Question:** Which part of the address names the computer? Which part names what you want? Where does one end, and where does the next one begin?

Copy the address to paper and draw a line between the parts. Then send the request.

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 200 OK
Server: practice-api
Date: Thu, 31 Dec 2026 17:16:36 GMT
Content-Type: application/json
Content-Length: 158

{"data": [
  {"id": 1, "name": "Lotus House 1", "city": "Hanoi", "type": "house", "price": 1220000, "guests": 6}
], "total": 1, "page": 1, "next_page": null}
```

One home fits. The server needed five facts to find it, and all five are in the address:

![The address of the request, cut into protocol, host, port, path and query](../../images/stage1/address_parts/01_five_parts.png)

</details>

## The five parts

| Part | Here | What it says |
| --- | --- | --- |
| **Protocol** | `http` | How the two programs talk. `https` is the same, but encrypted |
| **Host** | `127.0.0.1` | Which computer |
| **Port** | `8400` | Which program on that computer |
| **Path** | `/listings` | What you want |
| **Query** | `city=Hanoi&min_guests=6` | Which of them |

An address like this is also called a **URL**. The signs `://`, `:` and `?` only separate the parts.

## The part that nobody writes

One computer can run many servers at the same time. The **port** is the number of the door where one of them waits.

> **Question:** `http://homestay.example/listings` has no port. Does the request arrive at no door at all?

<details markdown="1">
<summary>Compare</summary>

It needs a door, like every request. When an address has no port, the client uses the usual one: **80** for `http`, and **443** for `https`.

</details>

The practice API waits at another door. That is why you have to write `8400`.

## Path or query?

> **Question:** There are no homes in Vinh. Which status code do you expect for `/listings?city=Vinh`?

```bash
curl -i 'http://127.0.0.1:8400/listings?city=Vinh'
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 200 OK
Server: practice-api
Date: Thu, 31 Dec 2026 17:16:36 GMT
Content-Type: application/json
Content-Length: 55

{"data": [], "total": 0, "page": 1, "next_page": null}
```

It is not a 404. The path names a thing: the collection of listings. It exists. The query only filters it, and "none" is a correct answer to a filter.

For `/listings/99` it was different. That path names one listing, and there is no such listing.

</details>

## Write a query

- A `?` starts it.
- A filter is a name, a `=` and a value: `city=Hue`. The name is a field of the data.
- A `&` separates two filters.
- This API also knows `min_` and `max_` in front of a field that holds a number: `min_guests=6`. Every API has its own names. Its documentation lists them.
- An address cannot hold a space. Write `%20` instead: `city=Hoi%20An`.

> **Question:** The address at the top of this page has quotes around it. What happens when you forget them?

Try it with your own shell:

```
curl http://127.0.0.1:8400/listings?city=Hanoi&min_guests=6
```

<details markdown="1">
<summary>Compare</summary>

Your shell reads the line before curl does. For the shell, `?` and `&` are signs with a meaning of their own.

**Mac:** zsh looks for a file that fits the `?`, finds none, and stops: `no matches found: http://127.0.0.1:8400/listings?city=Hanoi`. Nothing reaches the server.

**WSL:** bash reads `&` as "run this in the background". curl sends only the first half, and you get three homes. No error tells you that the second filter is missing.

</details>

So put quotes around every address with a `?`.

## A name that the server does not know

> **Question:** You write `town` instead of `city`. Do you get an error, no homes, or something else?

```bash
curl -sS 'http://127.0.0.1:8400/listings?town=Hue' | tail -1
```

Here `| tail -1` keeps only the last line. `-sS` turns off the progress display that curl shows when its output goes to another program. Error messages still come through.

<details markdown="1">
<summary>Compare</summary>

```text
], "total": 12, "page": 1, "next_page": null}
```

You get all 12, and no error. This server ignores what it does not know, and many real APIs do the same. So a 200 does not mean "you got what you meant". Count what comes back.

</details>

## A long list comes in pieces

> **Question:** You ask for all listings, but for only five at a time. What must the answer tell you, besides the five rows?

```bash
curl 'http://127.0.0.1:8400/listings?per_page=5'
```

<details markdown="1">
<summary>Compare</summary>

```text
{"data": [
  {"id": 1, "name": "Lotus House 1", "city": "Hanoi", "type": "house", "price": 1220000, "guests": 6},
  {"id": 2, "name": "Bamboo House 2", "city": "Hoi An", "type": "house", "price": 1650000, "guests": 6},
  {"id": 3, "name": "Lantern Room 3", "city": "Da Nang", "type": "room", "price": 650000, "guests": 2},
  {"id": 4, "name": "River Room 4", "city": "Hue", "type": "room", "price": 570000, "guests": 2},
  {"id": 5, "name": "Jasmine House 5", "city": "Sa Pa", "type": "house", "price": 1300000, "guests": 6}
], "total": 12, "page": 1, "next_page": 2}
```

It must tell you that there is more, and how to get it. Both are in the last line:

- `total`: how many rows there are in all.
- `next_page`: the number of the next page. You get it with `per_page=5&page=2`.
- `null` means "nothing". When `next_page` is `null`, you have the last page.

</details>

Servers cut a long list into **pages**, so that no answer gets too big. They also do it when you did not ask for it. If you say nothing, this server sends 20 rows. You can ask for more, but never for more than 50.

A page after the last one is empty. It is not an error, because the collection exists.

## Common mistakes

- No quotes around an address with a `?` or a `&`.
- A space in the address. Inside quotes, curl complains about the URL and sends nothing.
- You trust a 200, and never check if the filter worked.
- You take the first page for the whole list.

Press `n` and do the exercise.
