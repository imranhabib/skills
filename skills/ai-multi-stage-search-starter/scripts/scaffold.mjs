import { cpSync, existsSync, mkdirSync, readdirSync } from 'node:fs';
import { join, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const skillDirectory = fileURLToPath(new URL('..', import.meta.url));
const assets = join(skillDirectory, 'assets');

function scaffold(target, backend) {
  if (backend !== 'python' && backend !== 'node') {
    throw new Error('Choose python or node for the backend.');
  }

  const destination = resolve(target);
  const source = resolve(skillDirectory);
  if (destination === source || destination.startsWith(`${source}${sep}`)) {
    throw new Error('Choose a destination outside the skill directory.');
  }
  if (existsSync(destination) && readdirSync(destination).some(name => name !== '.git')) {
    throw new Error(`Choose an empty directory. ${destination} already contains files.`);
  }

  mkdirSync(destination, { recursive: true });
  const options = { recursive: true, errorOnExist: true, force: false };
  cpSync(join(assets, 'shared'), destination, options);
  cpSync(join(assets, backend), destination, options);
  console.log(`Created the ${backend} multi-stage search starter in ${destination}`);
}

const [target, backend = 'python', ...rest] = process.argv.slice(2);

if (target === '--help' || !target || rest.length) {
  console.log('Usage: node scaffold.mjs <destination> [python|node]');
  process.exitCode = target === '--help' ? 0 : 1;
} else {
  try {
    scaffold(target, backend);
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
