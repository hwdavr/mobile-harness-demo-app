// The approved syntax (mermaid-diagrams#FR-003), checked before Mermaid sees the source, which accepts more.

const MAX_BYTES = 16 * 1024;
const MAX_STATEMENTS = 256;
const MAX_NODES = 128;

const ID = '[A-Za-z][A-Za-z0-9_]*';
// Plain text: nothing that Mermaid reads as markup, a delimiter, an entity or the start of a comment.
const LABEL = '(?:(?!%%)[^\\[\\]{}()<>|"`;#\\\\])+';

// Lines of Mermaid syntax outside the baseline. Any other line that does not parse is a mistake in the source.
const OUTSIDE = new RegExp([
    '^(?:click|style|classDef|cssClass|linkStyle|link|links|callback|href|subgraph|end|direction|note|Note|loop|alt|else',
    '|opt|par|and|rect|critical|option|break|box|activate|deactivate|autonumber|title|accTitle|accDescr|actor|create',
    '|destroy|namespace)\\b',
    '|^(?:%%|---|<<)',
    '|:::|==>|-\\.|---|--x|--o|<-->|\\|>|<\\||\\*--|--\\*|o--|\\.\\.|-\\)|-x|->>\\+|->>-|\\{|\\(|\\||&',
    '|-->\\s*[A-Za-z][A-Za-z0-9_]*\\s*[\\[:]',
    '|\\s--\\s|^[A-Za-z][A-Za-z0-9_]*(?:\\[[^\\]]*\\])?\\s*->(?!>)'
].join(''));

const grammar = (pattern) => new RegExp(`^(?:${pattern})$`);

const HEADERS = {
    'flowchart TD': 'flowchart',
    'flowchart LR': 'flowchart',
    sequenceDiagram: 'sequence',
    classDiagram: 'class',
    'stateDiagram-v2': 'state'
};

// Per kind: which lines declare a name, which join two names, and whether both must be declared first.
const STATEMENTS = {
    flowchart: {
        declare: grammar(`(${ID})\\[(${LABEL})\\]`),
        join: grammar(`(${ID})\\s*-->\\s*(${ID})`),
        declaredOnly: false
    },
    sequence: {
        declare: grammar(`participant\\s+(${ID})(?:\\s+as\\s+(${LABEL}))?`),
        join: grammar(`(${ID})\\s*(?:->>|-->>)\\s*(${ID})\\s*:\\s*(${LABEL})`),
        declaredOnly: true
    },
    class: {
        declare: grammar(`class\\s+(${ID})`),
        join: grammar(`(${ID})\\s*-->\\s*(${ID})`),
        declaredOnly: true
    },
    state: {
        declare: grammar(`state\\s+(${ID})`),
        join: grammar(`(${ID}|\\[\\*\\])\\s*-->\\s*(${ID}|\\[\\*\\])`),
        declaredOnly: true
    }
};

function utf8Length(text) {
    let bytes = 0;
    for (const character of text) {
        const point = character.codePointAt(0);
        bytes += point < 0x80 ? 1 : point < 0x800 ? 2 : point < 0x10000 ? 3 : 4;
    }
    return bytes;
}

/** `{ status, source }`: 'ready' with the normalized source, else 'empty', 'invalid' or 'unsupported'. */
export function check(original) {
    if (original.length > MAX_BYTES || utf8Length(original) > MAX_BYTES) return { status: 'unsupported' };
    const lines = original.split(/\r\n|\r|\n/).map((line) => line.trim()).filter((line) => line !== '');
    if (lines.length === 0) return { status: 'empty' };
    const [header, ...statements] = lines;
    if (!Object.prototype.hasOwnProperty.call(HEADERS, header)) return { status: 'unsupported' };
    if (statements.length > MAX_STATEMENTS) return { status: 'unsupported' };
    const kind = STATEMENTS[HEADERS[header]];
    const declared = new Set();
    const used = new Set();
    for (const line of statements) {
        const declaration = kind.declare.exec(line);
        if (declaration) {
            declared.add(declaration[1]);
            continue;
        }
        const join = kind.join.exec(line);
        if (!join) return { status: OUTSIDE.test(line) ? 'unsupported' : 'invalid' };
        const ends = [join[1], join[2]];
        if (ends[0] === '[*]' && ends[1] === '[*]') return { status: 'invalid' };
        for (const end of ends.filter((name) => name !== '[*]')) used.add(end);
    }
    if (statements.length === 0) return { status: 'invalid' };
    if (kind.declaredOnly && [...used].some((name) => !declared.has(name))) return { status: 'invalid' };
    if (new Set([...declared, ...used]).size > MAX_NODES) return { status: 'unsupported' };
    return { status: 'ready', source: lines.join('\n') };
}
