// Runs the built script as the apps do: in a context with no browser or Node globals.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import vm from 'node:vm';

const file = (path) => readFileSync(new URL(path, import.meta.url), 'utf8');
const script = file('../../../android/app/src/main/assets/mermaid/mermaid-render.js');
const { cases, scriptSha256 } = JSON.parse(file('../../test-scenarios/note-editor-mermaid-render.json'));
const palette = JSON.stringify({
    background: '#ffffff', node: '#ffffff', border: '#686380', line: '#686380', text: '#191627'
});
const context = vm.createContext({});
vm.runInContext(script, context);
await new Promise((resolve) => setImmediate(resolve));
const render = (source) => JSON.parse(context.renderMermaid(source, palette));
const texts = (result) => result.shapes.filter((shape) => shape.type === 'text').map((shape) => shape.text);

test('both apps ship the checksummed script', () => {
    const ios = file('../../../ios/NotesTakingAppiOS/Resources/Mermaid/mermaid-render.js');
    for (const shipped of [script, ios]) assert.equal(createHash('sha256').update(shipped).digest('hex'), scriptSha256);
});

for (const vector of cases) {
    test(`${vector.id} is ${vector.status}`, () => {
        const result = render(vector.source);
        assert.equal(result.status, vector.status);
        if (vector.texts) assert.deepEqual(texts(result), vector.texts);
        else assert.deepEqual(Object.keys(result), ['status']);
    });
}

test('the shared SVG holds only a background, paths and escaped text', () => {
    const { svg } = render('flowchart TD\nA[Fish & chips]\nA --> B');
    assert.deepEqual([...new Set(svg.match(/<[A-Za-z]+/g))].sort(), ['<path', '<rect', '<svg', '<text']);
    assert.doesNotMatch(svg, /var\(|href|url\(|<script|<style|on\w+=/);
    assert.match(svg, />Fish &amp; chips</);
});

test('sizes over the limits are unsupported', () => {
    const chain = (count) => `flowchart TD\n${Array.from({ length: count }, (_, i) => `N${i} --> N${i + 1}`)
        .join('\n')}`;
    assert.equal(render(chain(127)).status, 'ready');
    assert.equal(render(chain(128)).status, 'unsupported');
    assert.equal(render(`flowchart TD\n${'A --> B\n'.repeat(257)}`).status, 'unsupported');
    assert.equal(render(`flowchart TD\nA[${'长'.repeat(6000)}]`).status, 'unsupported');
});

test('an unreadable palette fails without an SVG', () => {
    assert.equal(context.renderMermaid('flowchart TD\nA --> B', '{}'), '{"status":"failed"}');
});
