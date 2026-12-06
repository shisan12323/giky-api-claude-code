import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import { PluginManager } from './src/app/plugin/manager';

const root = process.argv[2]!;
const home = process.argv[3]!;
const manager = new PluginManager({kimiHomeDir: home, client: 'cli'});
const record = await manager.install(root);
assert.equal(record.id, 'giky-api-visual-workflows');
assert.equal(record.skills.length, 20);
assert.ok(record.root.startsWith(path.join(home, 'plugins', 'managed')));
const server = record.manifest?.mcpServers?.['giky-catalog'];
assert.ok(server && 'url' in server);
assert.equal(server.url, 'https://gikyapi.com/mcp');
assert.equal(server.enabled, false);
const entries = await fs.readdir(path.join(root, 'skills'), {withFileTypes: true});
const names = entries.filter(entry => entry.isDirectory()).map(entry => entry.name);
assert.equal(names.length, 20);
for (const name of names) {
  const filename = path.join('skills', name, 'SKILL.md');
  assert.deepEqual(await fs.readFile(path.join(record.root, filename)), await fs.readFile(path.join(root, filename)));
}
await manager.load();
assert.equal(manager.get(record.id)?.skills.length, 20);
console.log(JSON.stringify({installedSkills: 20, disabledMcpPersisted: true, nativeLibraryCommit: '914549ff404ade6c8ff5d55ad23c8d9c4fbf3e58'}));
