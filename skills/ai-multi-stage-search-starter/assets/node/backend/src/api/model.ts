export type RerankMode = 'demo' | 'llm';

export interface SearchQuery {
  q: string;
  category?: string;
}

export interface SearchResult {
  id: string;
  title: string;
  summary: string;
  source_url: string;
  explanation: string;
}

export interface SearchResponse {
  query: string;
  mode: RerankMode;
  results: SearchResult[];
}
