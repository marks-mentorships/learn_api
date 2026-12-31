## Hint 1

You need two requests, one after the other. Which endpoint makes an order? Which one takes it away?

## Hint 2

What is the number of Yen? Which number does the second request need in its path, and where do you get it? Does the key travel with both requests?

## Hint 3

The answer to an order holds its id, such as `{"id": 1, "cleaner_id": 1, ...}`. To read this order again, you send `GET /v1/orders/1`. To cancel it, you change one thing in that request.
