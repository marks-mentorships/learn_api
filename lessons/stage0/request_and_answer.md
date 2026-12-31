# What is a request?

> **Question:** You open a website. A second ago, that page was not on your computer. What did your browser have to do to get it?

Say it in one sentence, in your own words.

<details markdown="1">
<summary>Compare</summary>

Your browser sent a short message to another computer: "Give me this page." The other computer sent the page back.

</details>

## One asks, one answers

There are always two programs and two messages.

- The program that asks is the **client**. Its message is the **request**.
- The program that waits and answers is the **server**. Its message is the **answer**. Documentation often calls it the **response**.

Your browser is a client. The client always speaks first. The server only answers.

## A door for programs

> **Question:** Linh wants the price of a listing in a spreadsheet, every morning. Why is the web page a bad place to get it from?

<details markdown="1">
<summary>Compare</summary>

A web page is made for people. The price is in it, but so are pictures, buttons and colours. Next month the page looks different, and the program that read it breaks.

</details>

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

<details markdown="1">
<summary>Compare</summary>

```text
{"id": 3, "name": "Lantern Room 3", "city": "Da Nang", "type": "room", "price": 650000, "guests": 2}
```

Only data: the facts about one listing, each with its name. This format is called JSON. You will write it yourself in Stage 3.

</details>

Look at what you typed:

- `curl` is the client.
- `http://127.0.0.1:8400` is the server. `127.0.0.1` always means "this computer".
- `/listings/3` is the thing you want: listing number 3.

Now look at the second tab. The server saw you:

```
GET /listings/3  ->  200
```

> **Question:** You never typed `GET` or `200`. Who did?

Ask curl for the whole answer. The option `-i` means "include the first lines":

```bash
curl -i http://127.0.0.1:8400/listings/3
```

<details markdown="1">
<summary>Compare</summary>

```text
HTTP/1.1 200 OK
Server: practice-api
Date: Thu, 31 Dec 2026 17:19:58 GMT
Content-Type: application/json
Content-Length: 101

{"id": 3, "name": "Lantern Room 3", "city": "Da Nang", "type": "room", "price": 650000, "guests": 2}
```

- curl wrote `GET`. It is the **method** of your request, and it means "give me". curl uses it when you do not say anything else.
- The server wrote `200`. It is the **status code** of the answer, and it means "it worked".

</details>

## Three parts

An answer has three parts:

1. The first line, with the status code. The next lesson is about this number.
2. The lines below it are the **headers**: a name, a colon, a value. They describe the answer. Stage 2 is about them.
3. An empty line, and then the **body**: the data itself.

A request has the same three parts. Its first line says what you want: `GET /listings/3`.

![curl sends GET /listings/3 to the server. The server sends back 200, some headers and the data of listing 3](../../images/stage0/request_and_answer/01_request_and_answer.png)

## Is your browser a client too?

> **Question:** You open `http://127.0.0.1:8400/listings/3` in your browser. What will you see? And what will the second tab show?

Try it, and look at both.

<details markdown="1">
<summary>Compare</summary>

You see the same data, and the server prints the same line as before. This server gives every program the same answer. It could see which program asked: Stage 2 shows you the line that says it.

There may be a second line: `GET /favicon.ico  ->  404`. Browsers ask for a small picture for the tab, even when nobody told them to. This API has none.

</details>

## Common mistakes

- `curl: (7) Failed to connect` means that nobody listens at that address. Is `api-learn serve` running in its own tab?
- You type curl in the second tab, and nothing happens. That tab belongs to the server. Use the third one.
- You look for "the API" as a program to install. An API is not a program. It is the list of requests that a server answers.

Press `n` and do the exercise.
