# Document Extraction App

A small Python app that extracts the issuing agency and submission deadline from text. It returns each value with an exact quote from the input and leaves missing fields empty.

## Start locally

Use Python 3.12 or newer, [uv](https://docs.astral.sh/uv/), and Make.

```sh
make setup
make dev
```

Open `http://localhost:8000` and submit the fictional notice. The default demo reads `Agency:` and `Deadline:` lines and runs without an API key. To use another port, run `make dev PORT=8001` and open `http://localhost:8001`.

## Try structured model output

Export `OPENAI_API_KEY` and set `OPENAI_MODEL` to a model that supports structured output. Then start the app with `EXTRACT_MODE=llm make dev`. This mode sends the submitted text to OpenAI. The server checks that every quote appears verbatim in the text and that its value appears in the quote.

## Verify the demo

```sh
make eval
```

The eval sends two notices through `POST /api/extract`. It checks exact values and quotes for a complete notice, and it checks that a posting date does not fill the submission deadline field.
