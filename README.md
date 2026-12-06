# calc

A tiny calculator library.

```python
from calc import divide, percent, average

divide(10, 4)      # 2.5
percent(1, 4)      # 25.0
average([1, 2, 3]) # 2.0
```

## Development

```bash
pip install -e ".[test]"
pytest
```
