# Glossary

Words used in this course. The words every course shares (stage, item, lesson, exercise) are in the [engine glossary](https://github.com/marks-mentorships/learn_engine/blob/main/GLOSSARY.md).

## Using an API

**API**:
The set of requests that a server answers, for programs. It is not a program that you install.

**Client**:
The program that asks: curl, Postman, a browser, an app, a script.

**Server**:
The program that waits at a port for requests and answers them.
_Avoid_: using it for the database

**Request**:
The message a client sends. It has a method, an address, headers, and sometimes a body.

**Answer**:
The message a server sends back. It has a status code, headers, and often a body. Documentation calls it the response.

**Status code**:
The number in the first line of an answer. Its first digit says whose turn it is.

**Method**:
The word that says what a request wants: GET, POST, PUT or DELETE.
_Avoid_: verb, HTTP type

**Address**:
Protocol, host, port, path and query in one line. Also called a URL.

**Port**:
The number of the door where a server waits. 80 for http and 443 for https, when nobody writes one.

**Path**:
The part of the address that names a thing: `/bookings/12`.

**Query**:
The part after the `?`. It filters a collection: `city=Hue`.

**Page**:
One piece of a long list. `next_page` says if there is another one.

**Header**:
One line with a name, a colon and a value. It says something about the message.

**Key**:
A secret text that shows who is asking. It travels in a header. A key that an app gets when a person signs in is also called a token.
_Avoid_: password

**Body**:
The data in a request or in an answer. It comes after an empty line.

**JSON**:
The usual format of a body: names and values, in braces.

## Designing an API

**Endpoint**:
A method and a path that a server answers: `GET /bookings/{id}`.
_Avoid_: using it for one request with an id and a query

**Collection**:
All things of one kind: `/bookings`.

**Safe**:
A call that changes nothing on the server. GET is safe.

**Idempotent**:
A call that leaves the server the same when it is sent once or twice. GET, PUT and DELETE are idempotent. POST is not.

**Practice API**:
The server in this repo, `practice/server.py`. It reads a list of endpoints and answers like a real API.
