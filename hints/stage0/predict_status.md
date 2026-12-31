## Hint 1

Ask two questions about each request. Is there something at this path? And if it fails, whose turn is it?

## Hint 2

Are you not sure about a line? Then let the server tell you. Which option of curl shows the first line of the answer?

## Hint 3

The request from the lesson: `curl -i http://127.0.0.1:8400/listings/99`. Its answer starts with `HTTP/1.1 404 Not Found`. So the line would be:

`GET /listings/99  -> 404`
