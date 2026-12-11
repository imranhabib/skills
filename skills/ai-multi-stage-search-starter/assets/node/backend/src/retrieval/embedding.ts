import { pipeline, type FeatureExtractionPipeline } from '@huggingface/transformers';

const model = 'Xenova/bge-small-en-v1.5';
const queryPrefix = 'Represent this sentence for searching relevant passages: ';
let extractor: Promise<FeatureExtractionPipeline> | undefined;

export async function embed(texts: string[]): Promise<number[][]> {
  if (texts.length === 0) return [];
  extractor ??= pipeline('feature-extraction', model, { dtype: 'q8' });
  const features = await (await extractor)(texts, { pooling: 'mean', normalize: true });
  return features.tolist() as number[][];
}

export async function embedQuery(query: string): Promise<number[]> {
  const [vector] = await embed([queryPrefix + query]);
  return vector;
}

export function cosine(left: number[], right: number[]): number {
  if (left.length !== right.length) throw new Error('Stored vectors need to be regenerated. Run make seed.');
  let dot = 0;
  let leftNorm = 0;
  let rightNorm = 0;
  for (const [index, value] of left.entries()) {
    dot += value * right[index];
    leftNorm += value ** 2;
    rightNorm += right[index] ** 2;
  }
  return leftNorm && rightNorm ? dot / Math.sqrt(leftNorm * rightNorm) : 0;
}
