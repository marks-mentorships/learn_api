## Hint 1

Take each address apart first. Which of its parts can never be in the list of endpoints?

## Hint 2

Look for a line with the same method. Does its path fit too, when `{id}` may be any value? What if only one of the two fits?

## Hint 3

Two similar requests:

```
PUT http://127.0.0.1:8400/bookings/9  -> PUT /bookings/{id}
PUT http://127.0.0.1:8400/listings/9  -> none
```

The path of the second one is in the list, but only with `GET`.
