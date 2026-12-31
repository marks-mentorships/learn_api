# What is a request?

> **Question:** You open a website. A second ago, that page was not on your computer. What did your browser have to do to get it?

Say it in one sentence, in your own words. Then read on.

## One asks, one answers

Your browser sent a short message to another computer: "Give me this page." That message is a **request**. The other computer sent something back: the page. That is the **answer**. Documentation often calls it the **response**.

- The program that asks is the **client**. Here it is your browser.
- The program that waits for requests and answers them is the **server**.

The client always speaks first. The server only answers.

## A door for programs

> **Question:** Linh wants the price of a listing in a spreadsheet, every morning. Why is the web page a bad place to get it from?

A web page is made for people. The price is in it, but so are pictures, buttons and colours. Next month the page looks different, and the program that read it breaks.

So the company opens a second door, for programs. You send a request to it, and only the data comes back. That door is an **API** (application programming interface): the set of requests that a server answers, for programs.

The app on your phone uses one. So does the weather on your watch, and the shop that asks your bank for the money.

## Start the practice API

Open the second tab, and start the API of the homestay:

```bash
api-learn serve
```

```
The homestay API listens at http://127.0.0.1:8400
Every request shows up here. Stop the server with Ctrl + C.
```

The tab is busy now. That is right: the server waits for requests. Leave it open.

## Send a request

**curl** is a small program that sends one request and prints the answer. It has no window and no buttons. Your computer has it already.

> **Question:** The address below ends with `/listings/3`. What do you expect back: a web page, a number, or something else?

Type this in the third tab:

```bash
curl http://127.0.0.1:8400/listings/3
```

## What came back

```text
{"id": 3, "name": "Lantern Room 3", "city": "Da Nang", "type": "room", "price": 650000, "guests": 2}
```

Only data: the facts about one listing, each with its name. This format is called JSON. You will write it yourself in Stage 3.

Now look at what you typed.

- `curl` is the client.
- `http://127.0.0.1:8400` is the server. `127.0.0.1` always means "this computer".
- `/listings/3` is the thing you want: listing number 3.

Look at the second tab too. The server saw you:

```
GET /listings/3  ->  200
```

> **Question:** You never typed `GET` or `200`. Who did?

## What curl did not show you

Ask curl for the whole answer. The option `-i` means "include the first lines":

```bash
curl -i http://127.0.0.1:8400/listings/3
```

```text
HTTP/1.1 200 OK
Server: practice-api
Date: Thu, 31 Dec 2026 16:20:57 GMT
Content-Type: application/json
Content-Length: 101

{"id": 3, "name": "Lantern Room 3", "city": "Da Nang", "type": "room", "price": 650000, "guests": 2}
```

The answer has three parts:

1. The first line holds the **status code**. `200` is the server's word for "it worked". The next lesson is about this number.
2. The lines below it are the **headers**: a name, a colon, a value. They describe the answer. Stage 2 is about them.
3. An empty line, and then the **body**: the data itself.

A request has the same three parts. Its first line says what you want: `GET /listings/3`. The word **GET** is the **method**. It means "give me", and curl uses it when you do not say anything else.

![curl sends GET /listings/3 to the server. The server sends back 200, some headers and the data of listing 3](../../images/stage0/request_and_answer/01_request_and_answer.png)

## Is your browser a client too?

> **Question:** You open `http://127.0.0.1:8400/listings/3` in your browser. What will you see? And what will the second tab show?

Try it, and look at both.

You see the same data, and the server prints the same line as before. The server does not know if a person, a phone or a script asked. The same request gets the same answer.

There may be a second line: `GET /favicon.ico  ->  404`. Browsers ask for a small picture for the tab, even when nobody told them to. This API has none.

## Common mistakes

- `curl: (7) Failed to connect` means that nobody listens at that address. Is `api-learn serve` running in its own tab?
- You type curl in the second tab, and nothing happens. That tab belongs to the server. Use the third one.
- You look for "the API" as a program to install. An API is not a program. It is the list of requests that a server answers.

Press `n` and do the exercise.
