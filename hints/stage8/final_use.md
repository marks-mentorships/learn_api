## Hint 1

What do you have to find out before you can order? Which part of the documentation tells you how?

## Hint 2

Three things decide about the cleaner: the city, the price, and being free. Which of them can the server filter for you? And how is this key different from the one for the homestay API?

## Hint 3

This finds the free cleaners in Hanoi:

```
curl -H "X-Api-Key: $CLEANING_KEY" 'http://127.0.0.1:8402/v1/cleaners?city=Hanoi&free=yes'
```

An order needs a body too, and a second header that says its format.
