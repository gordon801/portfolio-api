# portfolio-api

An AWS Lambda function that runs the models for the demos on https://gordon801.github.io.

| Request | Body | Answer |
|---|---|---|
| `POST /classify` | An image file | `[{"name": "hamburger", "score": 0.94}, ...]`, the best three |
| `POST /generate` | None | `{"png": "<base64>"}`, a 256 x 256 grid of 16 paintings |

The food model comes from [mobile-net-food-101](https://github.com/gordon801/mobile-net-food-101).
The painting model comes from [impress-gan](https://github.com/gordon801/impress-gan).

## Run the tests

```sh
python3.12 -m venv .venv
.venv/bin/pip install -r src/requirements.txt pytest
cd src && ../.venv/bin/python -m pytest ../tests
```

## Deploy

Use a personal AWS profile. The first command must show the personal account.

```sh
aws sts get-caller-identity --profile personal
sam build
sam deploy --guided --stack-name portfolio-api --region ap-southeast-2 --profile personal
```

SAM asks if it is OK that the routes have no authentication. Answer yes, because the demos are public. SAM prints
the API URL at the end.

API Gateway accepts 1 request per second on average, with bursts of 5. It rejects the rest with status 429.

To stop all requests at once:

```sh
aws lambda put-function-concurrency --function-name portfolio-api --reserved-concurrent-executions 0 \
  --region ap-southeast-2 --profile personal
```

To start again, run `aws lambda delete-function-concurrency` with the same name, region and profile.

## Credits

`tests/hamburger.jpg` is a public domain photo by TheDapperDan, from
[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fast_food_hamburger_from_Sonic_Drive-In.jpg).
