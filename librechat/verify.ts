import assert from 'node:assert/strict';
import { readFileSync, readdirSync, realpathSync } from 'node:fs';
import path from 'node:path';
import { validateManifest } from './reference/plugins/manifest';
import { readMcpConfig, schemaVersion } from './reference/plugins/mcp';
import { parseSkillMarkdown } from './reference/skills/parse';

const root = realpathSync(process.argv[2]);
const read = (file: string) => readFileSync(path.join(root, file), 'utf8');
const manifest = validateManifest(JSON.parse(read('plugin.json')));
assert.equal(manifest.status, 'ok');
assert.deepEqual(manifest.diagnostics, []);
if (manifest.status !== 'ok') throw new Error('Invalid manifest');
assert.equal(manifest.manifest.name, 'giky-api-visual-workflows');
const pluginMcp = JSON.parse(read('mcp.json'));
const context = {
  realRoot: root,
  dataDirectory: root,
  declaredVersion: schemaVersion(manifest.manifest.$schema) ?? '',
};

async function verify() {
  const mcp = await readMcpConfig(pluginMcp, context);
  assert.deepEqual(mcp.diagnostics, []);
  assert.deepEqual(mcp.servers, [{
    name: 'giky_api',
    options: { source: 'plugin', type: 'streamable-http', url: 'https://gikyapi.com/mcp' },
  }]);
  const unsafe = structuredClone(pluginMcp);
  unsafe.mcpServers.giky_api.url = 'http://example.com/mcp';
  const rejected = await readMcpConfig(unsafe, context);
  assert.equal(rejected.servers.length, 0);
  assert.equal(rejected.diagnostics.length, 1);
  const skillDirs = readdirSync(path.join(root, 'skills'), { withFileTypes: true });
  assert.equal(skillDirs.length, 20);
  for (const entry of skillDirs) {
    assert.ok(entry.isDirectory());
    assert.deepEqual(readdirSync(path.join(root, 'skills', entry.name)), ['SKILL.md']);
    const parsed = parseSkillMarkdown(read(path.join('skills', entry.name, 'SKILL.md')));
    assert.equal(parsed.name, entry.name);
    assert.ok(parsed.description);
    assert.equal(parsed.parseError, undefined);
    assert.deepEqual(parsed.invalidBooleans, []);
  }
  console.log('LibreChat v0.8.9 verified the Agent Plugin manifest, one MCP definition, and 20 Skill frontmatters.');
}

verify().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
