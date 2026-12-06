import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';

const rev = 'd4e85d2205c78413ee27d631d7e3b7313556f21d';
const base = `https://raw.githubusercontent.com/LibreChat-AI/LibreChat/${rev}/packages/api/src/`;
const sourceFiles = ['plugins/constants.ts', 'plugins/manifest.ts', 'plugins/mcp.ts', 'plugins/paths.ts', 'skills/parse.ts', 'utils/env.ts'];
const hashes = {};
for (const relative of sourceFiles) {
  const response = await fetch(base + relative);
  assert.equal(response.status, 200);
  const body = await response.text();
  hashes[relative] = createHash('sha256').update(body).digest('hex');
  const target = path.resolve('reference', relative);
  await mkdir(path.dirname(target), { recursive: true });
  if (relative === 'utils/env.ts') {
    // The MCP validator imports only this provenance constant. Avoid loading
    // the unrelated full application environment and authentication modules.
    const exportLine = body.split('\n').find(line => line.startsWith('export const MCP_PLUGIN_SOURCE ='));
    assert.equal(exportLine, "export const MCP_PLUGIN_SOURCE = 'plugin';");
    await writeFile(target, exportLine + '\n');
  } else {
    await writeFile(target, body);
  }
}
console.log(JSON.stringify({ libreChatCommit: rev, referenceSha256: hashes }));
