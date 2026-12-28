# portfolio-api

An AWS Lambda function that runs the models for the demos on https://gordon801.github.io.

| Request | Body | Answer |
|---|---|---|
| `POST /classify` | An image file | `[{"name": "hamburger", "score": 0.94}, ...]`, the best three |

The food model comes from [mobile-net-food-101](https://github.com/gordon801/mobile-net-food-101).

## Run the tests

```sh
python3.12 -m venv .venv
.venv/bin/pip install -r src/requirements.txt pytest
cd src && ../.venv/bin/python -m pytest ../tests
```

## Credits

`tests/hamburger.jpg` is a public domain photo by TheDapperDan, from
[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fast_food_hamburger_from_Sonic_Drive-In.jpg).
