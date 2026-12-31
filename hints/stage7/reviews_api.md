## Hint 1

What does a client want to do with reviews? Write each wish as one short sentence. Which call is it?

## Hint 2

Two of the wishes are the same endpoint, once with a filter and once without. Which two? And for each line: who may do this, and does the client send a body?

## Hint 3

These lines are for the photos from the lesson, with a `PUT` added:

```
GET     /photos        200
POST    /photos        201  key  listing_id:number  url:text
PUT     /photos/{id}   200  key  listing_id:number  url:text
DELETE  /photos/{id}   204  key
```
