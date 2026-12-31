# Design before you build

## From memory

> **Question:** The network broke, and you do not know if your request arrived. With one of the four calls, sending it again can do harm. With which one, and what harm?

<details markdown="1">
<summary>Compare</summary>

With `POST`. If the first request arrived too, there are two bookings now.

</details>

## Two designs

Two engineers design an API for the guests of a hotel. These are the first two lines of each list:

```
Design A                       Design B
GET   /getAllGuests            GET   /guests
GET   /guestDetails?id=7       GET   /guests/{id}
```

> **Question:** Guest 7 must be deleted. Write down the line you expect, once for design A and once for design B.

<details markdown="1">
<summary>Compare</summary>

These are the next two lines:

```
Design A                       Design B
POST  /guest/new               POST    /guests
GET   /removeGuest/7           DELETE  /guests/{id}
```

![A stranger reads two lines of each design. For design B the guess is right, for design A it is not](../../images/stage7/design_rules/01_guess_the_next_line.png)

You guessed design B. Nobody guesses design A.

</details>

That is the test for a good design: **somebody who has never seen it can guess the next line.**

> **Question:** What does design B do differently? Find three things before you read on.

## The rules behind it

1. A path names a thing, and never an action. The method is the action.
2. A collection has a name in the plural, and it is the same name everywhere: `/guests`, `/guests/{id}`.
3. The id of one thing goes into the path. A filter goes into the query, and needs no endpoint of its own.
4. `GET` never changes anything.

> **Question:** `GET /removeGuest/7` does its job. Why is it dangerous all the same?

<details markdown="1">
<summary>Compare</summary>

Browsers, chat programs and search engines open links on their own, to show a preview or to fill an index. They use `GET`, because `GET` is safe. Somebody pastes the link into a chat, the chat loads a preview, and guest 7 is gone.

</details>

## Say what happened

A client looks at the status code first. When it works, the code depends on the call: 200 for reading and replacing, 201 for something new, 204 when nothing is left to show.

When it does not work, ask yourself three questions:

- Do I know who is asking, and may they do this?
- Is the request right: its path, its method, its body?
- Is everything fine on my own side?

You know a code for each case. The table is in the lesson "The number in the answer".

> **Question:** These are two answers to the same mistake. Which one would you like to get?

```
{"error": "Bad request"}
{"error": "nights must be a number. You sent \"4\"."}
```

<details markdown="1">
<summary>Compare</summary>

The second one. It names the field, the rule, and what you sent. You can repair your request without asking anybody.

</details>

## Who may do this?

In the list of an API, the word `key` means that an endpoint needs a key. Go through the list line by line and ask: may everybody do this?

> **Question:** Open `practice/homestay.txt` once more. Anybody can read all bookings, with the names of the guests. Would you build it like that?

<details markdown="1">
<summary>Compare</summary>

Please do not. A real API needs a key for every line with `/bookings`. The practice API leaves them open, so that you could start without a key.

</details>

A key only says who is asking. The server still has to check what this person may do. A guest with a good key may change their own booking, but not the booking of somebody else. That is a 403. Some APIs, such as GitHub, send a 404 here on purpose, so that nobody learns that the thing exists.

A program gets its key from the owner of the API. A person signs in, and the app then gets a key that works only for this person, and only for a while. Documentation calls it a **token**.

## From a message to a list

Linh writes: "Owners want to add photos to a listing. Every guest can look at them. When a photo is bad, the owner takes it away."

> **Question:** Mark the things in this message, and then what people do with them. How many endpoints do you need?

Write your list before you compare. One line is one endpoint: the method, the path, the status code, the word `key` where one is needed, and the fields of the body.

<details markdown="1">
<summary>Compare</summary>

```
# method  path            status  key, and the fields of the body
GET       /photos         200
POST      /photos         201     key  listing_id:number  url:text
DELETE    /photos/{id}    204     key
```

- The things are photos. The listings have their endpoints already.
- Add is `POST`, look at is `GET`, take away is `DELETE`.
- "Of a listing" is a filter: `/photos?listing_id=3`. So a photo needs the field `listing_id`.
- Everybody looks. Only owners add and take away, so these two lines need a key.
- There is no `PUT`, because nobody asked to change a photo.

</details>

## The same four steps every time

1. The things in the message become collections.
2. What people do with them becomes a call.
3. "Of a ..." becomes a field, and with it a filter.
4. Then ask for every line: who may do this?

Each field has a kind: `number`, `text` or `date`. The practice server refuses a body that does not fit.

Leave out what nobody asked for. You can add an endpoint later. You cannot take one away without breaking somebody's program.

## When the API changes

> **Question:** A hundred programs use your API. You add a field `phone` to a guest. A week later you rename `guest` to `guest_name`. Which of the two changes hurts?

<details markdown="1">
<summary>Compare</summary>

The second one. Clients ignore a new field. But a hundred programs look for `guest`, and stop at the same moment.

</details>

When you must change something like that, offer a new version next to the old one. That is why many paths begin with `/v1/`.

## Common mistakes

- An action in the path: `/addPhoto`, `/photos/3/remove`.
- One endpoint per filter: `/photosOfListing3`.
- The code 200 for everything, with an error in the body. A client that checks only the code thinks that it worked.
- Endpoints for things that somebody may need one day.

Press `n` and do the exercise.
