const test = require('node:test');
const assert = require('node:assert');

const BASE_URL = 'http://127.0.0.1:3000';

test('Express server is running', async () => {
    const response = await fetch(BASE_URL);

    assert.strictEqual(response.status, 200);
});

test('Hello API is accessible', async () => {
    const response = await fetch(`${BASE_URL}/api/hello`);

    assert.strictEqual(response.status, 200);

    const data = await response.json();

    assert.ok(data);
});

test('Students API is accessible', async () => {
    const response = await fetch(`${BASE_URL}/api/students`);

    assert.strictEqual(response.status, 200);

    const data = await response.json();

    assert.ok(data);
});
