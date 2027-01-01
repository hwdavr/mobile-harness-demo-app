// What both apps call. `renderMermaid(source, paletteJson)` returns JSON: a status of 'ready', 'empty', 'invalid',
// 'unsupported' or 'failed', and for 'ready' the size, the shapes and the SVG to share. The source is only ever a value.
import { flowchart } from '@mermaid-js/diagram-flowchart';
import { classDiagram } from '@mermaid-js/diagram-class';
import { sequence } from '@mermaid-js/diagram-sequence';
import { state } from '@mermaid-js/diagram-state';
import mermaid from '@mermaid-js/mermaid-base';
import { check } from './baseline.js';
import { paletteFrom, svgOf } from './export.js';
import { shapesOf } from './shapes.js';

const STATUS_BY_CODE = { SYNTAX: 'invalid', UNSUPPORTED_DIAGRAM: 'unsupported', LIMIT: 'unsupported' };

let registered = false;
const ready = mermaid.registerPlugins([flowchart, sequence, classDiagram, state]).then(() => {
    mermaid.initialize({ securityLevel: 'strict', maxTextSize: 16384, maxEdges: 256 });
    registered = true;
});

function render(source, paletteJson) {
    try {
        const checked = check(source);
        if (checked.status !== 'ready') return { status: checked.status };
        if (!registered) return { status: 'failed' };
        const palette = paletteFrom(paletteJson);
        const drawn = shapesOf(mermaid.renderSync(checked.source).svg);
        return { status: 'ready', ...drawn, svg: svgOf(drawn, palette) };
    } catch (error) {
        // Mermaid's message can quote the source, so only the kind of failure leaves this script.
        return { status: STATUS_BY_CODE[error && error.code] || 'failed' };
    }
}

globalThis.renderMermaid = (source, paletteJson) => JSON.stringify(render(source, paletteJson));

// Android passes the source as UTF-16LE bytes, as it does for code highlighting.
globalThis.renderMermaidFromUtf16 = (bytes, paletteJson) => {
    const units = new Uint16Array(bytes);
    let source = '';
    for (let index = 0; index < units.length; index += 8192) {
        source += String.fromCharCode.apply(null, units.subarray(index, index + 8192));
    }
    return ready.then(() => globalThis.renderMermaid(source, paletteJson));
};
