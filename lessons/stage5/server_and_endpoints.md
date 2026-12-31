# What is on the other side?

## From memory

> **Question:** Once curl said `Failed to connect`. Once you got a 404. In which of the two cases did your request reach a server?

<details markdown="1">
<summary>Compare</summary>

With the 404. Only a server can send a status code. In the other case, nobody was there.

</details>

## In the second tab

> **Question:** `api-learn serve` has been running in the second tab all the time. What is it doing right now, while you read this?

<details markdown="1">
<summary>Compare</summary>

Nothing. It waits.

</details>

## A program that waits

A **server** is a program that waits at a port for requests, and answers each one. It is not a special kind of computer. Your laptop is running a server right now.

People also call the computer "the server", when its only job is to run such programs.

> **Question:** In Stage 3 you made booking 58. You stop the server with **Ctrl + C** and start it again. Is the booking still there?

```bash
curl -i http://127.0.0.1:8400/bookings/58
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 17:19:59 GMT
Content-Type: application/json
Content-Length: 41

{"error": "There is no 58 in bookings."}
```

It is gone. The practice API keeps its data in memory, and a restart brings the first data back. You can break things and start again.

</details>

A real API keeps its data in a **database**, which is another program. Only the server talks to the database. A client never does. So the server can check every request before anything is read or changed.

## How the server finds the answer

> **Question:** `GET /listings/3` works, and `GET /hotels/3` does not. How does the server know the difference?

The answer is in a text file. Look into it:

```bash
cat practice/homestay.txt
```

<details markdown="1">
<summary>Compare</summary>

```text
# The endpoints of the homestay API. One line is one endpoint.
#
# method  path             status  key, or the fields of the body
GET       /listings        200
GET       /listings/{id}   200
GET       /bookings        200
GET       /bookings/{id}   200
POST      /bookings        201     listing_id:number  guest:text  check_in:date  nights:number
PUT       /bookings/{id}   200     listing_id:number  guest:text  check_in:date  nights:number
DELETE    /bookings/{id}   204
GET       /payouts         200     key
GET       /report          500     # broken on purpose
```

The server has a list. `/listings/{id}` is in it, and nothing in it begins with `/hotels`.

</details>

## One line, one endpoint

One line of the list is one **endpoint**: a method and a path that the server answers. The number is the status code when all goes well. The rest of the line says what the request needs: a key, or fields in the body.

`{id}` is a gap. Any value fits into it, so one line answers `/bookings/8`, `/bookings/9` and all the others.

![The request GET /bookings/8 arrives, one line of the list fits, the server reads the booking and answers 200](../../images/stage5/server_and_endpoints/01_request_meets_list.png)

> **Question:** How many endpoints of this API begin with `/bookings`? Two, or five?

<details markdown="1">
<summary>Compare</summary>

Five. `GET /bookings` and `POST /bookings` have the same path, but they do two different things. The method belongs to the endpoint.

</details>

## Two ways to miss

> **Question:** `/hosts` is not in the list. `/payouts` is, but only with `GET`. You send `GET /hosts`, and then `POST /payouts`. Will you get the same code twice?

The option `-X` sets the method.

```bash
curl -i http://127.0.0.1:8400/hosts
curl -i -X POST http://127.0.0.1:8400/payouts
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 17:19:59 GMT
Content-Type: application/json
Content-Length: 41

{"error": "There is nothing at /hosts."}
HTTP/1.1 405 Method Not Allowed
Server: practice-api
Date: Thu, 31 Dec 2026 17:19:59 GMT
Allow: GET
Content-Type: application/json
Content-Length: 56

{"error": "/payouts does not take POST. It takes GET."}
```

- **404**: no line of the list has this path. Or a line fits, and the thing itself is not there, like booking 58.
- **405**: the path is in the list, but not with this method. The header `Allow` names the methods that work.

</details>

## An API of your own

The practice server can read any list, also one that you write. One line is enough for an API.

Make a file with the name `my_list.txt` in the course folder, and write this line into it:

```
GET /bookings 200
```

Open one more tab, and start a second server with your list:

```bash
api-learn serve my_list.txt
```

```
The design API listens at http://127.0.0.1:8401
Every request shows up here. Stop the server with Ctrl + C.
```

It has the same data as the first one, but it waits at port 8401.

> **Question:** You ask your API for the bookings of Quan, and then for listing 3. What comes back?

```bash
curl 'http://127.0.0.1:8401/bookings?guest=Quan'
curl http://127.0.0.1:8401/listings/3
```

<details markdown="1">
<summary>Compare</summary>

```text
{"data": [
  {"id": 3, "listing_id": 2, "guest": "Quan", "check_in": "2027-08-29", "nights": 5},
  {"id": 32, "listing_id": 8, "guest": "Quan", "check_in": "2027-06-29", "nights": 2},
  {"id": 48, "listing_id": 11, "guest": "Quan", "check_in": "2027-08-11", "nights": 5},
  {"id": 49, "listing_id": 11, "guest": "Quan", "check_in": "2027-07-05", "nights": 3}
], "total": 4, "page": 1, "next_page": null}
{"error": "There is nothing at /listings/3."}
```

The listings are in its memory too. But your list has no line for them, so no client can get them. An API offers what its list says, and nothing else. (The practice server has one extra: `/` shows its list.)

</details>

So this is what **designing an API** means: you decide what is in that list. The practice server does the work behind each line by itself. In a real project, an engineer like Tuan writes that part.

## Common mistakes

- You change the list, and nothing happens. The server reads it only once, at the start. Stop it, and start it again.
- You call `/listings/3?lang=vi` an endpoint. That is one request. The endpoint behind it is `GET /listings/{id}`.
- You take the server and the database for the same thing.

Press `n` and do the exercise.
