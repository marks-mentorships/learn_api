## Hint 1

Count the rows of one answer, and read its last line. Do the two agree?

## Hint 2

What does `next_page` say after your first request? And after you asked for that page? When do you stop?

## Hint 3

The listings, five per page, need three requests:

```
curl 'http://127.0.0.1:8400/listings?per_page=5'
curl 'http://127.0.0.1:8400/listings?per_page=5&page=2'
curl 'http://127.0.0.1:8400/listings?per_page=5&page=3'
```

In the third answer, `next_page` is `null`.
