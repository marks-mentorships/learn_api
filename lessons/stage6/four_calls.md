# GET, POST, PUT and DELETE

## From memory

> **Question:** Two endpoints of an API have exactly the same path. What makes them two?

<details markdown="1">
<summary>Compare</summary>

The method. This page is about it.

</details>

## The life of a booking

> **Question:** Think of a booking, from the first day to the last. What can happen to it? Write down everything you can think of, and then put together what is the same kind of thing.

<details markdown="1">
<summary>Compare</summary>

Most lists end with four kinds. Somebody makes the booking, looks at it, changes it, or cancels it.

</details>

## Four kinds, four methods

An API has one method for each kind:

| Method | What it does | Example | Answer when it works |
| --- | --- | --- | --- |
| **GET** | Reads | `GET /bookings/20` | 200, with the booking |
| **POST** | Makes a new one | `POST /bookings` | 201, with the new booking |
| **PUT** | Replaces the old version with a new one | `PUT /bookings/20` | 200, with the new version |
| **DELETE** | Takes it away | `DELETE /bookings/20` | 204, with no body |

People also call them **CRUD**: create, read, update, delete.

![Four calls to one server: POST makes booking 58, GET reads booking 20, PUT replaces it, DELETE takes it away](../../images/stage6/four_calls/01_four_calls.png)

> **Question:** Three of the examples have a number in the path. `POST` has none. Why?

<details markdown="1">
<summary>Compare</summary>

A new booking has no number yet. You send it to the whole collection, and the server picks the number.

</details>

## One night more

Booking 20 belongs to Long:

```bash
curl http://127.0.0.1:8400/bookings/20
```

```text
{"id": 20, "listing_id": 4, "guest": "Long", "check_in": "2027-06-25", "nights": 1}
```

Long wants to stay for two nights, and not for one.

> **Question:** Only `nights` changes. Is it enough to send `{"nights": 2}`?

```bash
curl -i -X PUT -H "Content-Type: application/json" \
  -d '{"nights": 2}' http://127.0.0.1:8400/bookings/20
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 400 Bad Request
Server: practice-api
Date: Thu, 31 Dec 2026 17:16:36 GMT
Content-Type: application/json
Content-Length: 63

{"error": "Missing in the body: listing_id, guest, check_in."}
```

No. `PUT` means: "Forget the old version. Here is the new one." A booking without a guest is no booking, so the server refuses it.

</details>

Send all fields, also those that stay the same:

```bash
curl -i -X PUT -H "Content-Type: application/json" \
  -d '{"listing_id": 4, "guest": "Long", "check_in": "2027-06-25", "nights": 2}' \
  http://127.0.0.1:8400/bookings/20
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 200 OK
Server: practice-api
Date: Thu, 31 Dec 2026 17:16:36 GMT
Content-Type: application/json
Content-Length: 84

{"id": 20, "listing_id": 4, "guest": "Long", "check_in": "2027-06-25", "nights": 2}
```

You need `-X PUT` here. Without it, curl sends a `POST`, because there is a `-d`.

</details>

## DELETE takes away

> **Question:** You delete booking 20. Then you ask for it. What will the second answer say?

```bash
curl -i -X DELETE http://127.0.0.1:8400/bookings/20
curl -i http://127.0.0.1:8400/bookings/20
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 204 No Content
Server: practice-api
Date: Thu, 31 Dec 2026 17:16:36 GMT

HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 17:16:36 GMT
Content-Type: application/json
Content-Length: 41

{"error": "There is no 20 in bookings."}
```

The first answer has no body. There is nothing left to show, and the code 204 says so. Then nothing lives at this address any more: 404.

</details>

## When no answer comes

> **Question:** You send a request, and the network breaks. No answer comes. Did the server get your request?

<details markdown="1">
<summary>Compare</summary>

You cannot know. Maybe the request got lost on its way. Maybe the server did everything, and only the answer got lost.

</details>

So the useful question is another one: does it hurt to send it again? Documentation has two words for this:

- A call is **safe** when it changes nothing on the server.
- A call is **idempotent** when sending it twice leaves the server as if you had sent it once.

Which of the four are safe? Which are idempotent? The exercise "What if you send it twice?" lets you find out.

## A fifth one

Many APIs also have **PATCH**. It changes only the fields that you send, so `{"nights": 2}` is enough. The practice API does not have it.

> **Question:** You send a `PATCH` anyway. What will the server say?

```bash
curl -i -X PATCH http://127.0.0.1:8400/bookings/21
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 405 Method Not Allowed
Server: practice-api
Date: Thu, 31 Dec 2026 17:16:36 GMT
Allow: GET, PUT, DELETE
Content-Type: application/json
Content-Length: 74

{"error": "/bookings/21 does not take PATCH. It takes GET, PUT, DELETE."}
```

</details>

## When somebody says "types of API"

Four methods are one way to understand "the four types". Sometimes people mean four ways to build an API:

| Name | The idea | Where you meet it |
| --- | --- | --- |
| **REST** | Things have paths, and the method says what to do. This course | Most web APIs |
| **GraphQL** | One path for everything. The client writes down which fields it wants | Apps with many different screens |
| **gRPC** | One program calls a function in another one. People cannot read the messages | Between the servers of one company |
| **SOAP** | Long messages in XML, with strict rules | Older systems, such as banks |

Not sure which of the two somebody means? Ask.

## Common mistakes

- You send `PUT` with one field. This API says no. Some others say 200, and empty the rest.
- You use `POST` to change a booking. Now there are two.
- You build a `GET` that changes something. Stage 7 shows what can happen then.

Press `n` and do the exercise.
