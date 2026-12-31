## Hint 1

What does the server hold after the first request? Now the same request comes again. What is different after it?

## Hint 2

Let the server count for you: `curl -sS http://127.0.0.1:8400/bookings | tail -1` shows the total. What is it at the start, after the first request, and after the second one?

## Hint 3

An example with another collection. A shop has 10 orders. `POST /orders` arrives twice: now it has 12 orders. `DELETE /orders/4` arrives twice: now it has 9, because order 4 can go only once.
