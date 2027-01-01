// Writes the one script both apps ship, its notice and its checksum.
import { createHash } from 'node:crypto';
import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { build } from 'esbuild';

const targets = [
    '../../android/app/src/main/assets/mermaid',
    '../../ios/NotesTakingAppiOS/Resources/Mermaid'
];

const result = await build({
    entryPoints: ['src/index.js'],
    bundle: true,
    minify: true,
    format: 'iife',
    platform: 'neutral',
    mainFields: ['module', 'main'],
    write: false,
    banner: { js: '/* Mermaid 13.0.0 (MIT, see NOTICE.txt) with the notes apps\' renderer. Built, do not edit. */' }
});
const script = result.outputFiles[0].contents;
const checksum = createHash('sha256').update(script).digest('hex');
const notice = [
    'Mermaid 13.0.0\nhttps://github.com/mermaid-js/mermaid',
    readFileSync('node_modules/@mermaid-js/mermaid-base/LICENSE', 'utf8'),
    readFileSync('node_modules/@mermaid-js/core/THIRD_PARTY_NOTICES', 'utf8')
].join('\n\n');

const vectorsPath = '../test-scenarios/note-editor-mermaid-render.json';
const vectors = JSON.parse(readFileSync(vectorsPath, 'utf8'));
writeFileSync(vectorsPath, `${JSON.stringify({ ...vectors, scriptSha256: checksum }, null, 2)}\n`);
for (const target of targets) {
    mkdirSync(target, { recursive: true });
    writeFileSync(`${target}/mermaid-render.js`, script);
    writeFileSync(`${target}/NOTICE.txt`, notice);
}
console.log(`mermaid-render.js ${script.length} bytes, sha256 ${checksum}`);
