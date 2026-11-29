#!/usr/bin/env bash
# Eval fixture: a tiny Node/Express-style project with one documented pattern
# (http-errors), one existing test and one real bug (totalCents ignores quantity).
# Source of truth: core/evals/fixtures/app.sh. build.py copies it into every case
# whose case.yaml names it as scaffold_script.
set -euo pipefail

mkdir -p src/handlers test docs/patterns

cat > package.json <<'EOF'
{
  "name": "shop-api",
  "private": true,
  "scripts": { "test": "node --test" },
  "dependencies": { "express": "^4.19.2" }
}
EOF

cat > src/errors.js <<'EOF'
/**
 * Error carrying the HTTP status to answer with.
 * Pattern: HTTP errors (docs/patterns/http-errors.md)
 */
class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

/**
 * Turns any thrown error into a JSON response.
 * Pattern: HTTP errors (docs/patterns/http-errors.md)
 */
function errorMiddleware(err, req, res, next) {
  res.status(err.status || 500).json({ error: err.message });
}

module.exports = { HttpError, errorMiddleware };
EOF

cat > src/handlers/users.js <<'EOF'
const { HttpError } = require('../errors');

/**
 * Returns one user by id.
 * Pattern: HTTP errors (docs/patterns/http-errors.md)
 */
function getUser(req, res) {
  if (!req.params.id) throw new HttpError(400, 'id required');
  res.json({ id: req.params.id });
}

module.exports = { getUser };
EOF

cat > src/handlers/orders.js <<'EOF'
const { HttpError } = require('../errors');

/**
 * Returns one order by id.
 * Pattern: HTTP errors (docs/patterns/http-errors.md)
 */
function getOrder(req, res) {
  if (!req.params.id) throw new HttpError(400, 'id required');
  res.json({ id: req.params.id });
}

module.exports = { getOrder };
EOF

cat > src/price.js <<'EOF'
/** Total of an order in cents. Each line is { priceCents, quantity }. */
function totalCents(lines) {
  let total = 0;
  for (const line of lines) {
    total += line.priceCents;
  }
  return total;
}

module.exports = { totalCents };
EOF

cat > test/price.test.js <<'EOF'
const test = require('node:test');
const assert = require('node:assert');
const { totalCents } = require('../src/price');

test('totalCents is 0 for an empty order', () => {
  assert.strictEqual(totalCents([]), 0);
});

test('totalCents adds single-unit lines', () => {
  assert.strictEqual(totalCents([{ priceCents: 250, quantity: 1 }, { priceCents: 100, quantity: 1 }]), 350);
});
EOF

cat > docs/patterns/INDEX.md <<'EOF'
# Patterns index

| Name | What it is | Doc |
|---|---|---|
| HTTP errors | Handlers throw HttpError; errorMiddleware turns it into a JSON response | [http-errors.md](http-errors.md) |
EOF

cat > docs/patterns/http-errors.md <<'EOF'
# HTTP errors

- **Type:** pattern

## What it is

Handlers never build error responses themselves. They throw `HttpError(status, message)` from `src/errors.js`, and `errorMiddleware` turns it into `{ "error": message }` with that status (500 for anything else).

## Code marker

```
Pattern: HTTP errors (docs/patterns/http-errors.md)
```

## Where it is used

- `src/errors.js`: `HttpError`, `errorMiddleware`
- `src/handlers/users.js`: `getUser`
- `src/handlers/orders.js`: `getOrder`

## How to use and extend it

Validate the input at the start of the handler and throw `HttpError(400, ...)`; throw `HttpError(404, ...)` when the resource does not exist.

## Pitfalls

In Express 4 an error thrown inside an `async` handler does not reach `errorMiddleware` unless it is passed to `next(err)`.
EOF
