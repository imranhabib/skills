export interface SourceRecord {
  id: string;
  title: string;
  category: string;
  text: string;
  source_url: string;
  tags: string[];
}

export interface SourceAdapter {
  load(): SourceRecord[];
}
