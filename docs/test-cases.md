# Test Cases: Restful-booker API

## Scope and conventions
The goal is to check that the Restful-booker REST API behaves as documented: authentication,
booking CRUD, input validation and response contracts.

Test case IDs reflect the test groups, ordered by priority: Smoke (SMK), Auth (AUTH), CRUD (CRUD),
Negative (NEG), Boundary (BND).

**Source** (where the expected result comes from) takes one of four values:
- `apidoc`: the expected result is stated in the API documentation;
- `HTTP semantics (assumption)`: apidoc is silent, the expected result follows HTTP standards;
- `domain logic (assumption)`: apidoc is silent, the expected result follows business logic;
- `observed`: behavior is ambiguous, recorded as is.

**Automation** takes one of:
- `planned`: the test asserts the expected result and is expected to pass;
- `planned, xfail(strict=True) → BUG-xx`: the test asserts the expected result, the API currently deviates;
- `planned (verify first)`: actual behavior is not checked yet; check it in Postman, then update Source and Automation.

**Cleanup:** every test creates its own booking with unique values; seed bookings are never used. Deleting test data afterwards is deferred until all cases are automated (see `docs/test-strategy.md` §5); tests that create data without cleanup are marked `# TODO(cleanup)` in code.

## Assumptions
The apidoc describes only positive scenarios and their status codes. Everything below is an assumption.
- Failed authentication (`POST /auth` with wrong credentials) is expected to return 401. The API returns 200 with `{"reason": "Bad credentials"}`.
- Missing or invalid token on write endpoints (PUT, PATCH, DELETE) is expected to return 401 (RFC 9110). The API returns 403.
- Invalid input in `POST /booking` (empty body, missing required field, wrong type, wrong date format) is expected to return 400. The API returns 500 or accepts the data.
- `checkout` earlier than `checkin` is invalid (domain logic). The API accepts it.
- A non-existent or invalid booking id is expected to return 404.
- `additionalneeds` is optional; the other fields of a booking are required.
- A non-existent booking id on PUT, PATCH and DELETE is expected to return 404. The API returns 405.
- `totalprice` must not be negative (domain logic). The API accepts negative values.
- `totalprice` equal to 0 is valid (bonus bookings); `checkin` equal to `checkout` is valid (same-day stay). Both are recorded as observed.
- `firstname` must not be empty (domain logic). The API accepts an empty string.

## Checklist
- GET /ping: health check, 201
- POST /auth with correct credentials: 200, returns token
- POST /booking: creates a booking, 200
- GET /booking/{id}: returns the created booking, 200
- GET /booking and filters (firstname, lastname, checkin/checkout): 200, list of ids
- PUT /booking/{id}: 200, replaces the whole booking (token or Basic Auth)
- PATCH /booking/{id}: 200, changes only the sent fields (token or Basic Auth)
- DELETE /booking/{id}: 201, then GET returns 404 (token or Basic Auth)
- PUT / PATCH / DELETE without token: expected 401 (actual 403, xfail → BUG-06)
- PUT / PATCH / DELETE with invalid token: expected 401 (actual 403, xfail → BUG-06)
- POST /auth with wrong credentials: expected 401 (actual 200 + "Bad credentials", xfail → BUG-05)
- POST /booking with empty body or a missing required field: expected 400 (actual 500, xfail → BUG-01)
- POST /booking with `totalprice` as a string: expected 400 (actual 200, xfail → BUG-02)
- POST /booking with non-ISO dates: expected 400 (actual 200, dates are silently reinterpreted, xfail → BUG-03)
- POST /booking with `checkout` before `checkin`: expected 400 (actual 200, xfail → BUG-04)
- GET /booking/{id} with a non-existent or invalid id: 404
- DELETE / PUT / PATCH with a non-existent id: expected 404 (actual 405, xfail → BUG-07)
- Negative `totalprice`: expected 400 (actual 200, xfail → BUG-08)
- `totalprice` equal to 0: 200 (observed)
- Empty `firstname`: expected 400 (actual 200, xfail → BUG-09)
- Very long `firstname` (1000 characters): 200 (observed)
- `checkin` equal to `checkout`: 200 (observed)

## Test cases

### Smoke
| ID | Title | Priority | Preconditions | Steps | Expected result | Source | Automation |
|---|---|---|---|---|---|---|---|
| SMK-01 | Health check | High | none | GET /ping | 201 Created, body `Created` | apidoc (status), observed (body) | planned |
| SMK-02 | Get auth token | High | Credentials configured in `.env` | POST /auth with valid credentials | 200, body has a non-empty `token` field | apidoc | planned |
| SMK-03 | Create booking and read it back | High | none | 1. POST /booking with a valid body<br>2. GET /booking/{bookingid} | POST: 200, body `{"bookingid", "booking": {...}}`, fields match the request.<br>GET: 200, booking object without wrapper, fields match | apidoc | planned |

### Auth
The group checks the access mechanism (Cookie token, Basic Auth, missing or invalid credentials) for each write method. Data semantics are covered in CRUD.

| ID | Title | Priority | Preconditions | Steps | Expected result | Source | Automation |
|---|---|---|---|---|---|---|---|
| AUTH-01 | Update booking (PUT) with token in Cookie | High | Valid token from POST /auth, booking created | PUT /booking/{id} with `Cookie: token=<token>` | 200 | apidoc | planned |
| AUTH-02 | Update booking (PATCH) with Basic Auth | High | Basic Auth header built from credentials in `.env`, booking created | PATCH /booking/{id} with `Authorization: Basic ...` and one changed field | 200 | apidoc | planned |
| AUTH-03 | Delete booking with token in Cookie | High | Valid token, booking created | DELETE /booking/{id} with `Cookie: token=<token>` | 201 Created | apidoc | planned |
| AUTH-04 | Delete booking with Basic Auth | Medium | Basic Auth header, booking created | DELETE /booking/{id} with `Authorization: Basic ...` | 201 Created | apidoc | planned |
| AUTH-05 | Update booking (PUT) without token | Medium | Booking created | PUT /booking/{id} without token | 401 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-06 |
| AUTH-06 | Update booking (PATCH) without token | Medium | Booking created | PATCH /booking/{id} without token | 401 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-06 |
| AUTH-07 | Delete booking without token | Medium | Booking created | DELETE /booking/{id} without token | 401 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-06 |
| AUTH-08 | Update booking (PUT) with invalid token | Medium | Booking created | PUT /booking/{id} with an invalid token | 401 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-06 |
| AUTH-09 | Update booking (PATCH) with invalid Basic Auth | Medium | Booking created | PATCH /booking/{id} with invalid `Authorization: Basic ...` | 401 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-06 |
| AUTH-10 | Delete booking with invalid token | Medium | Booking created | DELETE /booking/{id} with an invalid token | 401 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-06 |
| AUTH-11 | Get token with invalid credentials | Medium | none | POST /auth with invalid credentials | 401 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-05 |

### CRUD
| ID | Title | Priority | Preconditions | Steps | Expected result | Source | Automation |
|---|---|---|---|---|---|---|---|
| CRUD-01 | Create booking with all fields | High | none | 1. POST /booking with all fields, including `additionalneeds`<br>2. GET /booking/{bookingid} | POST: 200, fields in `booking` match the request.<br>GET: 200, all fields match | apidoc | planned |
| CRUD-02 | Create booking without optional field | Medium | none | POST /booking without `additionalneeds` | 200, booking created | observed | planned |
| CRUD-03 | Get list of booking ids | High | Booking created | GET /booking | 200, list of objects with `bookingid`, the created id is in the list | apidoc | planned |
| CRUD-04 | Filter by firstname | Medium | Booking created with a unique firstname | GET /booking?firstname={unique} | 200, list contains the created id | apidoc | planned |
| CRUD-05 | Filter by lastname | Medium | Booking created with a unique lastname | GET /booking?lastname={unique} | 200, list contains the created id | apidoc | planned |
| CRUD-06 | Filter by checkin and checkout | Medium | Booking created with known dates | GET /booking?checkin={date}&checkout={date} | 200, list contains the created id | apidoc | planned (verify first) |
| CRUD-07 | Filter with no matches | Medium | none | GET /booking?firstname=NoSuchName | 200, empty list | observed | planned |
| CRUD-08 | Replace booking (PUT) | High | Valid token, booking created | 1. PUT /booking/{id} with a full new body<br>2. GET /booking/{id} | PUT: 200, full booking with new values.<br>GET: all fields equal the new values | apidoc | planned |
| CRUD-09 | Update booking partially (PATCH) | High | Valid token, booking created | 1. PATCH /booking/{id} with one field<br>2. GET /booking/{id} | PATCH: 200.<br>GET: only the sent field changed, the others are unchanged | apidoc | planned |
| CRUD-10 | Delete booking and read back | High | Valid token, booking created | 1. DELETE /booking/{id}<br>2. GET /booking/{id} | DELETE: 201 Created.<br>GET: 404 | apidoc (DELETE), HTTP semantics (404) | planned |

### Negative
| ID | Title | Priority | Preconditions | Steps | Expected result | Source | Automation |
|---|---|---|---|---|---|---|---|
| NEG-01 | Create booking with empty body | High | none | POST /booking with an empty body | 400 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-01 |
| NEG-02 | Create booking with a missing required field | High | none | POST /booking without one field; parametrize: firstname, lastname, totalprice, depositpaid, bookingdates | 400 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-01 |
| NEG-03 | Create booking with `totalprice` as a string | Medium | none | POST /booking with `"totalprice": "abc"` | 400 | HTTP semantics (assumption); type per apidoc | planned, xfail(strict=True) → BUG-02 |
| NEG-04 | Create booking with non-ISO dates | Medium | none | POST /booking; parametrize `bookingdates`: "01 december 2026", "01-12-2026" | 400 | HTTP semantics (assumption); format per apidoc | planned, xfail(strict=True) → BUG-03 |
| NEG-05 | Create booking with `checkout` before `checkin` | Medium | none | POST /booking with `checkout` earlier than `checkin` | 400 | domain logic (assumption) | planned, xfail(strict=True) → BUG-04 |
| NEG-06 | Get booking with a non-existent or invalid id | High | none | GET /booking/{id}; parametrize: 999999999, abc, -1, 0 | 404 | HTTP semantics (assumption) | planned |
| NEG-07 | Delete booking with a non-existent id | Medium | Valid token | DELETE /booking/999999999 | 404 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-07 |
| NEG-08 | Update booking (PUT) with a non-existent id | Medium | Valid token | PUT /booking/999999999 with a valid body | 404 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-07 |
| NEG-09 | Update booking (PATCH) with a non-existent id | Medium | Valid token | PATCH /booking/999999999 with one field | 404 | HTTP semantics (assumption) | planned, xfail(strict=True) → BUG-07 |
| NEG-10 | Get booking without Accept header | Low | Booking created | GET /booking/{id} without `Accept` | 200, booking returned | observed | planned |
| NEG-11 | Create booking without Content-Type header | Low | none | POST /booking without `Content-Type` | 200, booking created | observed | planned |

### Boundary
| ID | Title | Priority | Preconditions | Steps | Expected result | Source | Automation |
|---|---|---|---|---|---|---|---|
| BND-01 | `totalprice` equals 0 | Low | none | POST /booking with `"totalprice": 0` | 200, booking created, `totalprice` is 0 | observed | planned |
| BND-02 | Negative `totalprice` | Low | none | POST /booking with `"totalprice": -1` | 400 | domain logic (assumption) | planned, xfail(strict=True) → BUG-08 |
| BND-03 | `checkin` equals `checkout` | Low | none | POST /booking with the same date in both fields | 200, booking created | observed | planned |
| BND-04 | Empty `firstname` | Low | none | POST /booking with `"firstname": ""` | 400 | domain logic (assumption) | planned, xfail(strict=True) → BUG-09 |
| BND-05 | Very long `firstname` | Low | none | POST /booking with a 1000-character `firstname` | 200, booking created, `firstname` is stored in full | observed | planned |

## Defect mapping (provisional)
Final IDs and reports are created in `docs/bugs/` (step 11). A deviation found in a `(verify first)` case gets a new BUG-xx.

| Bug | Summary | Cases | Severity |
|---|---|---|---|
| BUG-01 | POST /booking returns 500 instead of 400 for empty body or missing required field | NEG-01, NEG-02 | Medium |
| BUG-02 | POST /booking accepts `totalprice` as a string | NEG-03 | Low |
| BUG-03 | POST /booking accepts non-ISO dates and silently reinterprets them (`01-12-2026` is stored as `2026-01-12`) | NEG-04 | Medium |
| BUG-04 | POST /booking accepts `checkout` earlier than `checkin` | NEG-05 | Low |
| BUG-05 | POST /auth with wrong credentials returns 200 instead of 401 | AUTH-11 | Low |
| BUG-06 | Write endpoints return 403 instead of 401 for missing or invalid credentials | AUTH-05 to AUTH-10 | Low |
| BUG-07 | PUT, PATCH and DELETE with a non-existent id return 405 instead of 404 | NEG-07, NEG-08, NEG-09 | Low |
| BUG-08 | POST /booking accepts a negative `totalprice` | BND-02 | Low |
| BUG-09 | POST /booking accepts an empty `firstname` | BND-04 | Low |
