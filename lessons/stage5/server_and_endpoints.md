# What is on the other side?

## From memory

> **Question:** Once curl said `Failed to connect`. Once you got a 404. In which of the two cases did your request reach a server?

This page starts with the other case.

## A program that waits

> **Question:** `api-learn serve` has been running in the second tab all the time. What is it doing right now, while you read this?

Nothing. It waits. That is what a **server** is: a program that waits at a port for requests, and answers each one.

It is not a special kind of computer. Your laptop is running a server right now. People also call the computer "the server", when its only job is to run such programs.

Stop it with **Ctrl + C**, and ask for listing 3:

```
curl: (7) Failed to connect to 127.0.0.1 port 8400 after 0 ms: Couldn't connect to server
```

Nobody waits at door 8400 now. So nobody is there to say 404.

> **Question:** In Stage 3 you made booking 58. You start the server again. Is the booking still there?

Start it, and look:

```bash
curl -i http://127.0.0.1:8400/bookings/58
```

## What came back

```text
HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 16:26:51 GMT
Content-Type: application/json
Content-Length: 41

{"error": "There is no 58 in bookings."}
```

It is gone. The practice API keeps its data in memory, and a restart brings the first data back. You can break things and start again.

A real API keeps its data in a **database**, which is another program. Only the server talks to the database. A client never does. So the server can check every request before anything is read or changed.

## How the server finds the answer

> **Question:** `GET /listings/3` works, and `GET /hotels/3` does not. How does the server know the difference?

It has a list. The list of the practice API is a text file:

```bash
cat practice/homestay.txt
```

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

One line is one **endpoint**: a method and a path that the server answers. The number is the status code when all goes well. The rest of the line says what the request needs: a key, or fields in the body.

`{id}` is a gap. Any value fits into it, so one line answers `/bookings/8`, `/bookings/9` and all the others.

![The request GET /bookings/8 arrives, one line of the list fits, the server reads the booking and answers 200](../../images/stage5/server_and_endpoints/01_request_meets_list.png)

> **Question:** How many endpoints of this API begin with `/bookings`? Two, or five?

Five. `GET /bookings` and `POST /bookings` have the same path, but they do two different things. The method belongs to the endpoint.

## Two ways to miss

> **Question:** `/hosts` is not in the list. `/payouts` is, but only with `GET`. You send `GET /hosts`, and then `POST /payouts`. Will you get the same code twice?

The option `-X` sets the method.

```bash
curl -i http://127.0.0.1:8400/hosts
```

```text
HTTP/1.1 404 Not Found
Server: practice-api
Date: Thu, 31 Dec 2026 16:26:51 GMT
Content-Type: application/json
Content-Length: 41

{"error": "There is nothing at /hosts."}
```

```bash
curl -i -X POST http://127.0.0.1:8400/payouts
```

```text
HTTP/1.1 405 Method Not Allowed
Server: practice-api
Date: Thu, 31 Dec 2026 16:26:51 GMT
Allow: GET
Content-Type: application/json
Content-Length: 56

{"error": "/payouts does not take POST. It takes GET."}
```

- **404**: no line of the list has this path.
- **405**: the path is in the list, but not with this method. The header `Allow` names the methods that work.

## An API of your own

> **Question:** The practice server reads its list from a text file. How many lines do you need for an API of your own?

One. Make a file with the name `my_list.txt` in the course folder, and write this line into it:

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

It has the same data as the first one, but it waits at port 8401. Ask it for the bookings of Quan, and then for a listing:

```bash
curl 'http://127.0.0.1:8401/bookings?guest=Quan'
```

```text
{"data": [
  {"id": 3, "listing_id": 2, "guest": "Quan", "check_in": "2027-08-29", "nights": 5},
  {"id": 32, "listing_id": 8, "guest": "Quan", "check_in": "2027-06-29", "nights": 2},
  {"id": 48, "listing_id": 11, "guest": "Quan", "check_in": "2027-08-11", "nights": 5},
  {"id": 49, "listing_id": 11, "guest": "Quan", "check_in": "2027-07-05", "nights": 3}
], "total": 4, "page": 1, "next_page": null}
```

```bash
curl http://127.0.0.1:8401/listings/3
```

```text
{"error": "There is nothing at /listings/3."}
```

The listings are in its memory. But your list has no line for them, so no client can get them. An API offers what its list says, and nothing else.

So this is what **designing an API** means: you decide what stands in that list. The practice server does the work behind each line by itself. In a real project, an engineer like Tuan writes that part.

## Common mistakes

- You change the list, and nothing happens. The server reads it only once, at the start. Stop it, and start it again.
- You call `/listings/3?lang=vi` an endpoint. That is one request. The endpoint behind it is `GET /listings/{id}`.
- You take the server and the database for the same thing.

Press `n` and do the exercise.
