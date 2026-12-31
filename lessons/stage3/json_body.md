# What is a body?

## From memory

> **Question:** Every answer of this API says which format it has. In which header?

You need that header soon.

## More than an address can hold

So far you only asked for things. Now a guest called Thu wants to book listing 4, from 2027-08-10, for 3 nights.

> **Question:** The server needs these facts. Where in the request would you put them?

You could squeeze them into the address. But an address should name a thing, and servers write addresses into their logs.

A request has a better place. After the headers comes an empty line, and then the **body**: the data that you send. A request that only asks has none. A request that brings something has one.

## Facts that a program can read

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

A program can calculate with `3`. It cannot calculate with `"3"`, because that is text. The quotes tell it which of the two you mean.

These are the rules:

- `{` and `}` stand around an **object**: pairs of a name and a value.
- Every name stands in double quotes. A colon comes after it.
- Text stands in double quotes. Numbers, `true`, `false` and `null` do not.
- A comma stands between two pairs. No comma comes after the last one.
- `[` and `]` stand around a list.
- A date is text. Most APIs want it like this: year, month, day.

JSON forgives nothing. With one comma missing, the server cannot read any of it.

## Send it

`-d` (data) puts a body into the request.

> **Question:** You do not tell the server that this is JSON. Will it find out?

```bash
curl -i -d '{"listing_id": 4, "guest": "Thu", "check_in": "2027-08-10", "nights": 3}' http://127.0.0.1:8400/bookings
```

## What came back

```text
HTTP/1.1 415 Unsupported Media Type
Server: practice-api
Date: Thu, 31 Dec 2026 16:24:16 GMT
Content-Type: application/json
Content-Length: 101

{"error": "The body must be JSON. Your Content-Type header says application/x-www-form-urlencoded."}
```

A server does not guess the format. It reads a header, and curl wrote one for you: `application/x-www-form-urlencoded`. That is the format of old web forms. It is not true here.

> **Question:** Which header repairs this, and with which value? You have seen both in every answer of this API.

Add it to the command with `-H`, and send it. Then read on.

## The booking exists

```bash
curl -i -H "Content-Type: application/json" -d '{"listing_id": 4, "guest": "Thu", "check_in": "2027-08-10", "nights": 3}' http://127.0.0.1:8400/bookings
```

```text
HTTP/1.1 201 Created
Server: practice-api
Date: Thu, 31 Dec 2026 16:24:16 GMT
Location: /bookings/58
Content-Type: application/json
Content-Length: 83

{"id": 58, "listing_id": 4, "guest": "Thu", "check_in": "2027-08-10", "nights": 3}
```

> **Question:** You sent four facts, and the booking has five. The server's tab says `POST`, and you never typed that. Who decided these two things?

- The server gave the booking the number 58. Only the server knows which number is free. The header `Location` says where the new booking lives.
- curl chose the method **POST**, because you used `-d`. It means "here is something new".
- The code is `201`: created.

This is the whole request, as it went to the server:

![A request with four parts: the method and path, the headers, an empty line, and the body with the facts of the booking](../../images/stage3/json_body/01_request_with_a_body.png)

Look at the new booking in its own place:

```bash
curl http://127.0.0.1:8400/bookings/58
```

```text
{"id": 58, "listing_id": 4, "guest": "Thu", "check_in": "2027-08-10", "nights": 3}
```

## When the server says no

> **Question:** You write the date as `10 August`. After the answer, whose turn is it? And how do you find out what to repair?

```bash
curl -i -H "Content-Type: application/json" -d '{"listing_id": 4, "guest": "Thu", "check_in": "10 August", "nights": 3}' http://127.0.0.1:8400/bookings
```

```text
HTTP/1.1 400 Bad Request
Server: practice-api
Date: Thu, 31 Dec 2026 16:24:16 GMT
Content-Type: application/json
Content-Length: 78

{"error": "check_in must be a date like 2027-07-14. You sent \"10 August\"."}
```

The first digit says that it is your turn. The body says what to repair. Change only that, and send it again. Many servers name one mistake at a time, so you may need more than one round.

## The quotes around it

JSON is full of double quotes. So the whole body stands in single quotes, and your shell leaves it alone.

A long body is easier to write in a file. `-d @booking.json` sends what the file `booking.json` holds.

## Common mistakes

- You forget the `Content-Type` header, and get a 415. Some other APIs say 400.
- A comma after the last pair, or none between two pairs.
- `"nights": "3"`: the number became text.
- You send the command twice, "to be sure". Now there are two bookings.

Press `n` and do the exercise.
