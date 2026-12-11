# Semantic Search Starter

Search two sample records by meaning. The app embeds the records at startup, embeds each query, and sorts the records by cosine similarity.

Use Python 3.12 or newer, uv, and Make.

```sh
make setup
make dev
```

Open `http://127.0.0.1:8000` and try the two suggested searches. The first use downloads the FastEmbed model weights. The model then runs locally without an API key. Use `make dev PORT=8001` to choose another port.

Run `make eval` to check that both paraphrased queries return the expected first record through the API. Edit `records.json` and restart the app to try your own records.
