# What is a body?

## From memory

> **Question:** Every answer with a body says which format the body has. In which header?

<details markdown="1">
<summary>Compare</summary>

`Content-Type`. Its value was `application/json`. You need both on this page.

</details>

## More than an address can hold

So far you only asked for things. Now a guest called Thu wants to book listing 4, from 2027-08-10, for 3 nights.

> **Question:** The server needs these facts. Where in the request would you put them?

<details markdown="1">
<summary>Compare</summary>

You could squeeze them into the address. But an address should name a thing, and servers write addresses into their logs. The headers are only for facts about the message.

There is a better place: the third part, after the empty line.

</details>

## Facts that a program can read

The third part of a request is the **body**: the data that you send. A request that only asks has no body. A request that brings something has one.

The body needs a format that both sides understand. Nearly every API uses **JSON**:

```
{
  "listing_id": 4,
  "guest": "Thu",
  "check_in": "2027-08-10",
  "nights": 3
}
```

> **Question:** `"Thu"` has quotes, and `3` has none. Why?

<details markdown="1">
<summary>Compare</summary>

A program can calculate with `3`. It cannot calculate with `"3"`, because that is text. The quotes tell it which of the two you mean.

</details>

## The rules of JSON

- `{` and `}` go around an **object**: pairs of a name and a value.
- Every name has double quotes around it, and a colon after it.
- Text has double quotes too. Numbers, `true`, `false` and `null` have none.
- A comma separates two pairs. There is no comma after the last one.
- `[` and `]` go around a list.
- A date is text. Most APIs want it like this: year, month, day.

JSON forgives nothing. With one comma missing, the server cannot read any of it.

## Send it

`-d` (data) puts a body into the request.

> **Question:** You do not tell the server that this is JSON. Will it find out?

```bash
curl -i -d '{"listing_id": 4, "guest": "Thu", "check_in": "2027-08-10", "nights": 3}' \
  http://127.0.0.1:8400/bookings
```

A `\` at the end of a line means: the command goes on in the next line.

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 415 Unsupported Media Type
Server: practice-api
Date: Thu, 31 Dec 2026 17:19:58 GMT
Content-Type: application/json
Content-Length: 101

{"error": "The body must be JSON. Your Content-Type header says application/x-www-form-urlencoded."}
```

This server does not guess the format. It reads a header, and curl wrote one for you: `application/x-www-form-urlencoded`. That is the format of web forms. It is not true here.

</details>

> **Question:** Which header repairs this, and with which value?

Add it to the command with `-H`, and send it again.

<details markdown="1">
<summary>Compare</summary>

```bash
curl -i -H "Content-Type: application/json" \
  -d '{"listing_id": 4, "guest": "Thu", "check_in": "2027-08-10", "nights": 3}' \
  http://127.0.0.1:8400/bookings
```

```text
HTTP/1.1 201 Created
Server: practice-api
Date: Thu, 31 Dec 2026 17:19:58 GMT
Location: /bookings/58
Content-Type: application/json
Content-Length: 83

{"id": 58, "listing_id": 4, "guest": "Thu", "check_in": "2027-08-10", "nights": 3}
```

</details>

## The booking exists

> **Question:** You sent four facts, and the booking has five. The server's tab says `POST`, and you never typed that. Who decided these two things?

<details markdown="1">
<summary>Compare</summary>

- The server gave the booking the number 58. Only the server knows which number is free. The header `Location` says where the new booking lives.
- curl chose the method **POST**, because you used `-d`. It means "here is something new".

</details>

The code `201` says it in one word: created. This is the whole request, as it went to the server:

![A request with four parts: the method and path, the headers, an empty line, and the body with the facts of the booking](../../images/stage3/json_body/01_request_with_a_body.png)

Look at the new booking in its own place:

```bash
curl http://127.0.0.1:8400/bookings/58
```

## When the server says no

> **Question:** You write the date as `10 August`. After the answer, whose turn is it? And how do you find out what to repair?

```bash
curl -i -H "Content-Type: application/json" \
  -d '{"listing_id": 4, "guest": "Thu", "check_in": "10 August", "nights": 3}' \
  http://127.0.0.1:8400/bookings
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 400 Bad Request
Server: practice-api
Date: Thu, 31 Dec 2026 17:19:58 GMT
Content-Type: application/json
Content-Length: 78

{"error": "check_in must be a date like 2027-07-14. You sent \"10 August\"."}
```

The first digit says that it is your turn. The body says what to repair. Change only that, and send it again. Many servers name one mistake at a time, so you may need more than one round.

</details>

## The quotes around it

JSON is full of double quotes. So put single quotes around the whole body. Then your shell leaves it alone.

A long body is easier to write in a file. `--data-binary @booking.json` sends what the file `booking.json` holds.

## Common mistakes

- You forget the `Content-Type` header, and get a 415. Some other APIs say 400.
- A comma after the last pair, or none between two pairs.
- `"nights": "3"`: the number became text.
- You send the command twice, "to be sure". Now there are two bookings.

Press `n` and do the exercise.
