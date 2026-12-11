import { useRef, useState } from 'react'
import type { FormEvent } from 'react'

type SearchResult = {
  id: string
  title: string
  summary: string
  source_url: string
  explanation: string
}

type SearchResponse = {
  query: string
  mode: 'demo' | 'llm'
  results: SearchResult[]
}

type SearchState =
  | { status: 'idle' }
  | { status: 'loading'; query: string }
  | { status: 'success'; response: SearchResponse }
  | { status: 'error' }

const suggestions = ['Hurricane forecast', 'Recent earthquakes']

export default function App() {
  const [query, setQuery] = useState('')
  const [search, setSearch] = useState<SearchState>({ status: 'idle' })
  const currentRequest = useRef<AbortController | null>(null)

  async function runSearch(input: string) {
    const term = input.trim()
    if (!term) return

    currentRequest.current?.abort()
    const request = new AbortController()
    currentRequest.current = request
    setQuery(term)
    setSearch({ status: 'loading', query: term })

    try {
      const params = new URLSearchParams({ q: term })
      const response = await fetch(`/api/search?${params}`, { signal: request.signal })
      if (!response.ok) throw new Error(`Search returned HTTP ${response.status}`)
      const data = (await response.json()) as SearchResponse
      if (!request.signal.aborted) setSearch({ status: 'success', response: data })
    } catch {
      if (!request.signal.aborted) setSearch({ status: 'error' })
    }
  }

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    void runSearch(query)
  }

  return (
    <main className="min-h-screen bg-paper px-5 pb-16 text-ink sm:px-8">
      <div className="mx-auto max-w-3xl pt-12 sm:pt-20">
        <header className="border-t-4 border-accent pt-8 sm:pt-10">
          <h1 className="font-serif text-4xl tracking-tight sm:text-6xl">Search public sources</h1>
          <p className="mt-4 max-w-xl text-base leading-relaxed text-muted">
            Search the starter collection and see why each source matches.
          </p>
        </header>

        <form className="mt-8" onSubmit={handleSubmit} role="search">
          <label htmlFor="search-query" className="mb-2 block text-sm font-semibold">
            Search query
          </label>
          <div className="flex flex-col gap-2 sm:flex-row">
            <input
              id="search-query"
              type="search"
              name="q"
              required
              maxLength={200}
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              className="min-w-0 flex-1 rounded-lg border border-line bg-surface px-4 py-3 text-ink focus:border-accent focus:outline-2 focus:outline-accent"
            />
            <button
              type="submit"
              className="rounded-lg bg-accent px-6 py-3 font-semibold text-white hover:bg-accent-dark focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent"
            >
              Search
            </button>
          </div>
        </form>

        <div className="mt-5 flex flex-wrap items-center gap-2">
          <p className="mr-1 text-sm font-semibold text-muted">Try a search</p>
          {suggestions.map((suggestion) => (
            <button
              key={suggestion}
              type="button"
              onClick={() => void runSearch(suggestion)}
              className="rounded-full border border-line bg-surface px-4 py-2 text-sm font-medium hover:border-accent hover:bg-accent-soft focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent"
            >
              {suggestion}
            </button>
          ))}
        </div>

        <div role="status" className="mt-9 text-sm text-muted">
          {search.status === 'loading' && <p>Searching for “{search.query}”…</p>}
          {search.status === 'success' && (
            <p>
              {search.response.results.length}{' '}
              {search.response.results.length === 1 ? 'result' : 'results'} for “{search.response.query}”
              {search.response.mode === 'demo' && ' · Demo ranking'}
            </p>
          )}
        </div>

        {search.status === 'error' && (
          <p role="alert" className="mt-3 rounded-lg border border-red-300 bg-red-50 px-4 py-3 text-red-900">
            Search failed. Check that the backend is running and try again.
          </p>
        )}

        {search.status === 'success' && search.response.results.length > 0 && (
          <section aria-labelledby="results-heading" className="mt-3">
            <h2 id="results-heading" className="sr-only">Search results</h2>
            <ol className="grid gap-3">
              {search.response.results.map((result) => (
                <li key={result.id} className="rounded-xl border border-line bg-surface px-5 py-5 sm:px-6">
                  <article>
                    <h3 className="font-serif text-2xl leading-tight">{result.title}</h3>
                    <p className="mt-2 leading-relaxed text-muted">{result.summary}</p>
                    <p className="mt-3 text-sm leading-relaxed">
                      <span className="block font-semibold">Why it matches</span>
                      {result.explanation}
                    </p>
                    <a
                      href={result.source_url}
                      aria-label={`View source for ${result.title}`}
                      className="mt-4 inline-block text-sm font-semibold text-accent underline decoration-line underline-offset-4 hover:decoration-accent focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent"
                    >
                      View source
                    </a>
                  </article>
                </li>
              ))}
            </ol>
          </section>
        )}
      </div>
    </main>
  )
}
