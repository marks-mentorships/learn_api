## Hint 1

Go through the rules in the lesson, one by one. Which line breaks which rule?

## Hint 2

Say for each line what the client wants: read, make, replace, or take away. That gives you the method. What is left for the path? And which line could a filter replace?

## Hint 3

Two lines from another list:

```
GET  /removeGuest/{id}  200   becomes  DELETE /guests/{id} 204
GET  /guestsFromHanoi   200   is not needed: GET /guests?city=Hanoi does it
```
