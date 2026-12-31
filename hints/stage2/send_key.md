## Hint 1

What does the server say when you ask without a key? Which header does it want?

## Hint 2

The header has a name, the word `Bearer`, and the key. Which option of curl adds a header? And which quotes let your shell put the key in the place of `$HOMESTAY_KEY`?

## Hint 3

Another API wants the header `X-Api-Key`, and the key is in the variable `SHOP_KEY`:

```
curl -H "X-Api-Key: $SHOP_KEY" http://shop.example/orders
```
