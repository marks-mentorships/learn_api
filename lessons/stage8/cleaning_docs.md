# Cleaning API, version 1

This is the final. There is no lesson for it. You get what you would get at work: the documentation of the API.

Start the API in its own tab with `api-learn serve cleaning`.

## Base address

`http://127.0.0.1:8402`

## Authentication

Every request needs your key in the header `X-Api-Key`. Your key is `cleaning-key`.

## Cleaners

### GET /v1/cleaners

Returns the cleaners, 20 per page.

| Parameter | Meaning |
| --- | --- |
| `city` | Only cleaners in this city |
| `free` | `yes`: only cleaners who can take an order. `no`: only those who cannot |
| `max_rate` | Only cleaners who cost at most this much |
| `page` | The number of the page |

Every cleaner has these fields:

| Field | Kind | Meaning |
| --- | --- | --- |
| `id` | number | The number of the cleaner |
| `name` | text | The first name |
| `city` | text | Where the cleaner works |
| `rate` | number | The price of one hour, in VND |
| `free` | text | `yes` or `no` |

## Orders

### POST /v1/orders

Orders a cleaning. The body is JSON, and all fields are required.

| Field | Kind | Meaning |
| --- | --- | --- |
| `cleaner_id` | number | Who comes |
| `listing_id` | number | Where to clean |
| `day` | date, such as `2027-07-01` | When |
| `hours` | number | For how long |

Returns 201 and the order, with its `id`.

### GET /v1/orders/{id}

Returns one order.

### DELETE /v1/orders/{id}

Cancels an order. Returns 204.

## Errors

The body of an error holds one sentence in the field `error`.

| Code | Meaning |
| --- | --- |
| 400 | A field is missing, or its value does not fit |
| 401 | The key is missing or wrong |
| 404 | There is no such order |
| 415 | The body is not marked as JSON |

Go back to the course window, and do the exercise.
