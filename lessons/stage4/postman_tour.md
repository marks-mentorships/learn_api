# The same request, with buttons

## From memory

> **Question:** A request has a method, an address, headers, and sometimes a body. How do you give each of them to curl?

Write four short lines. The table on this page lets you check them.

## Why another program?

> **Question:** curl can send every request in this course. Why would anybody want a window with buttons?

<details markdown="1">
<summary>Compare</summary>

You see the whole request at once. A long answer is easy to read. And the program remembers what you sent yesterday.

</details>

**Postman** is the best known program of this kind. It is a client, just like curl and your browser. The API does not change, and the requests do not change either.

## Install it

Download it from [postman.com/downloads](https://www.postman.com/downloads/).

**Mac:** open the file, and move Postman to your applications.

**WSL:** take the version for Windows, and install it in Windows, not in Ubuntu.

Then start it. Postman asks you to sign in. You do not need an account for this course. Choose the lightweight API client, which works without one.

Postman changes its window from time to time. If a button is not where this page says, look for its name.

## Find your way

This is a request in Postman:

![A sketch of the Postman window with a POST request: method, address, Send, the tabs Params, Headers and Body, and the answer below](../../images/stage4/postman_tour/01_postman_and_curl.png)

> **Question:** Where did `-d` go? Where did `-H` go? And where do you see what `-i` shows?

<details markdown="1">
<summary>Compare</summary>

| In curl | In Postman |
| --- | --- |
| nothing for `GET`, and `-d` for `POST` | The list to the left of the address. It says `GET` at first |
| the address | The box next to it |
| `?city=Hanoi` | The tab **Params**, one row per filter |
| `-H` | The tab **Headers**, one row per header |
| `-d` | The tab **Body**: choose **raw**, and then **JSON** |
| Enter | The button **Send** |
| `-i` | Always there: the code is next to the answer, and its headers have a tab |

The address and the tab **Params** show the same query. Change one of them, and the other one follows.

</details>

## Send your first request

Is `api-learn serve` still running? Then do this:

1. Press **New** in the sidebar, and choose **HTTP**.
2. Leave the method on `GET`. Type the address `http://127.0.0.1:8400/listings/6`.
3. Press **Send**.

> **Question:** What will Postman show? And what will the server's tab print?

<details markdown="1">
<summary>Compare</summary>

The answer is the one that curl gets. The server's tab prints the same line as always: `GET /listings/6  ->  200`. The server sees no buttons. It sees a request.

</details>

**WSL:** Postman runs in Windows, and the server runs in Ubuntu. If Postman cannot connect, type `localhost` instead of `127.0.0.1`.

## Where did the header go?

> **Question:** With curl, a JSON body without the right header got a 415. In Postman you choose **JSON** from a list. What do you think happens to the header?

<details markdown="1">
<summary>Compare</summary>

Postman writes it. To see all the headers it adds, open the tab **Headers** and press **hidden** at the top.

</details>

That is comfortable. It also means that a request can hold lines you never saw. When an answer surprises you, look there first.

## From Postman to curl

The button **Code** in the right sidebar turns your request into a command. Choose **cURL**, and copy it.

> **Question:** You get an error, and Tuan wants to see it too. Do you send a screenshot of Postman, or the curl command?

<details markdown="1">
<summary>Compare</summary>

The command. Tuan can run it, change it, and get the same error. Take your key out before you send it.

</details>

## Which one, and when?

- Use **Postman** to get to know a new API, to read long answers, and to try ten small changes.
- Use **curl** in a script, in a message to a colleague, and on a computer without a screen.

## Common mistakes

- The server does not run, and Postman says that it could not send the request. Start `api-learn serve`.
- The body is set to **Text**, and not to **JSON**. You get a 415.
- You share a screenshot, and your key is in the tab **Headers**.

Press `n` and do the exercise.
