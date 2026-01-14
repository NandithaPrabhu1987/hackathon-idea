# Tests

This folder contains test files for the project.

## Running Tests

```bash
npm test
# or
pytest
```

## Test Structure

- **unit/** - Unit tests for individual components
- **integration/** - Integration tests
- **e2e/** - End-to-end tests

## Writing Tests

- Write tests for all new features
- Maintain high code coverage
- Use descriptive test names
- Test edge cases and error conditions

## Example Test

```javascript
// Example Jest test
describe('Feature Name', () => {
  test('should do something', () => {
    expect(true).toBe(true);
  });
});
```

```python
# Example pytest test
def test_feature():
    assert True
```

## Best Practices

- Keep tests isolated and independent
- Use fixtures and mocks appropriately
- Test behavior, not implementation
- Write tests before fixing bugs (TDD)
