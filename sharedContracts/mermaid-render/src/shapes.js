// Turns Mermaid's SVG into the few shapes the apps draw: paths of M, L, C and Z, and single lines of text. Colors are
// roles, which each app maps to its theme. Anything this does not know fails the render rather than being dropped.

const ROLES = {
    _mb: 'node', _sbg: 'node', _ab: 'node',
    _nb: 'border', _pb: 'border', _ar: 'border',
    _l: 'line', _ah: 'line', _alc: 'line', _sc: 'line', _trc: 'line',
    _ct: 'text', _tx: 'text', _pt: 'text', _nt: 'text', _at: 'text', _stc: 'text', _stx: 'text'
};
const KNOWN = new Set([
    'svg', 'g', 'rect', 'circle', 'ellipse', 'line', 'polygon', 'polyline', 'path', 'text', 'tspan'
]);
const ENTITIES = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'" };
const INHERITED = ['fill', 'stroke', 'stroke-width', 'stroke-dasharray', 'font-size', 'font-weight', 'font-style',
    'text-anchor'];
const KAPPA = 0.5522847498;

function fail() {
    throw new Error('unexpected markup');
}

function decode(text) {
    return text.replace(/&(#x?[0-9a-fA-F]+|[a-z]+);/g, (entity, name) => {
        if (name[0] !== '#') return Object.prototype.hasOwnProperty.call(ENTITIES, name) ? ENTITIES[name] : fail();
        const point = name[1] === 'x' ? parseInt(name.slice(2), 16) : parseInt(name.slice(1), 10);
        return String.fromCodePoint(point);
    });
}

function parse(svg) {
    const root = { tag: '#root', attributes: {}, children: [] };
    const open = [root];
    const tokens = /<(\/?)([A-Za-z][\w:-]*)((?:\s+[\w:-]+="[^"]*")*)\s*(\/?)>|([^<]+)/g;
    let end = 0;
    for (let match = tokens.exec(svg); match; match = tokens.exec(svg)) {
        if (match.index !== end) fail();
        end = tokens.lastIndex;
        const parent = open[open.length - 1];
        const [, closing, tag, list, selfClosing, text] = match;
        if (text !== undefined) {
            parent.children.push({ text: decode(text) });
        } else if (closing) {
            if (open.pop().tag !== tag) fail();
        } else {
            if (!KNOWN.has(tag)) fail();
            const attributes = {};
            for (const pair of list.matchAll(/([\w:-]+)="([^"]*)"/g)) attributes[pair[1]] = decode(pair[2]);
            const element = { tag, attributes, children: [] };
            parent.children.push(element);
            if (!selfClosing) open.push(element);
        }
    }
    if (end !== svg.length || open.length !== 1) fail();
    return root.children.find((child) => child.tag === 'svg') || fail();
}

function number(value, fallback) {
    if (value === undefined) return fallback === undefined ? fail() : fallback;
    const parsed = Number(value.endsWith('px') ? value.slice(0, -2) : value);
    return Number.isFinite(parsed) ? parsed : fail();
}

const round = (value) => (Number.isFinite(value) ? Math.round(value * 100) / 100 : fail());

// A literal color is one of Mermaid's per-participant tints, which the app's own node colors replace.
function role(paint, literal) {
    if (paint === undefined || paint === 'none') return null;
    const variable = /^var\(--(_\w+)/.exec(paint);
    if (variable) return ROLES[variable[1]] || fail();
    return /^#[0-9a-fA-F]{3,8}$/.test(paint) ? literal : fail();
}

function strokeWidth(value) {
    if (value === undefined) return 1;
    return value.startsWith('var(') ? 1 : number(value);
}

// The corner or quarter circle from the current point to (x, y), bending toward (cornerX, cornerY).
function quarter(fromX, fromY, cornerX, cornerY, x, y) {
    return ['C', fromX + (cornerX - fromX) * KAPPA, fromY + (cornerY - fromY) * KAPPA,
        x + (cornerX - x) * KAPPA, y + (cornerY - y) * KAPPA, x, y];
}

function rectangle(x, y, width, height, radius) {
    const r = Math.max(0, Math.min(radius, width / 2, height / 2));
    const right = x + width;
    const bottom = y + height;
    if (r === 0) return [['M', x, y], ['L', right, y], ['L', right, bottom], ['L', x, bottom], ['Z']];
    return [
        ['M', x + r, y], ['L', right - r, y], quarter(right - r, y, right, y, right, y + r),
        ['L', right, bottom - r], quarter(right, bottom - r, right, bottom, right - r, bottom),
        ['L', x + r, bottom], quarter(x + r, bottom, x, bottom, x, bottom - r),
        ['L', x, y + r], quarter(x, y + r, x, y, x + r, y), ['Z']
    ];
}

function ellipse(cx, cy, rx, ry) {
    return [
        ['M', cx + rx, cy], quarter(cx + rx, cy, cx + rx, cy + ry, cx, cy + ry),
        quarter(cx, cy + ry, cx - rx, cy + ry, cx - rx, cy), quarter(cx - rx, cy, cx - rx, cy - ry, cx, cy - ry),
        quarter(cx, cy - ry, cx + rx, cy - ry, cx + rx, cy), ['Z']
    ];
}

// An SVG elliptical arc as cubic curves (SVG 1.1, appendix F.6).
function arc(x1, y1, rx, ry, degrees, large, sweep, x2, y2) {
    if (x1 === x2 && y1 === y2) return [];
    if (rx === 0 || ry === 0) return [['L', x2, y2]];
    const phi = (degrees * Math.PI) / 180;
    const cos = Math.cos(phi);
    const sin = Math.sin(phi);
    const dx = (x1 - x2) / 2;
    const dy = (y1 - y2) / 2;
    const px = cos * dx + sin * dy;
    const py = -sin * dx + cos * dy;
    let a = Math.abs(rx);
    let b = Math.abs(ry);
    const scale = (px * px) / (a * a) + (py * py) / (b * b);
    if (scale > 1) {
        a *= Math.sqrt(scale);
        b *= Math.sqrt(scale);
    }
    const divisor = a * a * py * py + b * b * px * px;
    const factor = (large === sweep ? -1 : 1) * Math.sqrt(Math.max(0, (a * a * b * b - divisor) / divisor));
    const ox = (factor * a * py) / b;
    const oy = (-factor * b * px) / a;
    const cx = cos * ox - sin * oy + (x1 + x2) / 2;
    const cy = sin * ox + cos * oy + (y1 + y2) / 2;
    const start = Math.atan2((py - oy) / b, (px - ox) / a);
    let span = Math.atan2((-py - oy) / b, (-px - ox) / a) - start;
    if (!sweep && span > 0) span -= 2 * Math.PI;
    if (sweep && span < 0) span += 2 * Math.PI;
    const pieces = Math.max(1, Math.ceil(Math.abs(span) / (Math.PI / 2)));
    const step = span / pieces;
    const handle = (4 / 3) * Math.tan(step / 4);
    const at = (x, y) => [cx + a * cos * x - b * sin * y, cy + a * sin * x + b * cos * y];
    const curves = [];
    for (let index = 0; index < pieces; index += 1) {
        const from = start + step * index;
        const to = from + step;
        curves.push(['C',
            ...at(Math.cos(from) - handle * Math.sin(from), Math.sin(from) + handle * Math.cos(from)),
            ...at(Math.cos(to) + handle * Math.sin(to), Math.sin(to) - handle * Math.cos(to)),
            ...at(Math.cos(to), Math.sin(to))]);
    }
    return curves;
}

function pathData(data) {
    const tokens = data.match(/[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?/g) || [];
    const commands = [];
    let index = 0;
    let command = null;
    let x = 0;
    let y = 0;
    let startX = 0;
    let startY = 0;
    const next = () => number(tokens[index++]);
    while (index < tokens.length) {
        if (/[A-Za-z]/.test(tokens[index])) command = tokens[index++];
        if (command === 'M' || command === 'L') {
            x = next();
            y = next();
            commands.push([command, x, y]);
            if (command === 'M') {
                startX = x;
                startY = y;
                command = 'L';
            }
        } else if (command === 'H' || command === 'V') {
            if (command === 'H') x = next();
            else y = next();
            commands.push(['L', x, y]);
        } else if (command === 'C') {
            const curve = [next(), next(), next(), next(), next(), next()];
            [x, y] = curve.slice(4);
            commands.push(['C', ...curve]);
        } else if (command === 'Q') {
            const [qx, qy, toX, toY] = [next(), next(), next(), next()];
            commands.push(['C', x + ((qx - x) * 2) / 3, y + ((qy - y) * 2) / 3,
                toX + ((qx - toX) * 2) / 3, toY + ((qy - toY) * 2) / 3, toX, toY]);
            x = toX;
            y = toY;
        } else if (command === 'A') {
            const [rx, ry, turn, large, sweep, toX, toY] = [next(), next(), next(), next(), next(), next(), next()];
            commands.push(...arc(x, y, rx, ry, turn, large !== 0, sweep !== 0, toX, toY));
            x = toX;
            y = toY;
        } else if (command === 'Z' || command === 'z') {
            commands.push(['Z']);
            x = startX;
            y = startY;
            command = null;
        } else {
            fail();
        }
    }
    return commands;
}

function points(list, closed) {
    const values = list.trim().split(/[\s,]+/).map((value) => number(value));
    if (values.length < 4 || values.length % 2 !== 0) fail();
    const commands = [];
    for (let index = 0; index < values.length; index += 2) {
        commands.push([index === 0 ? 'M' : 'L', values[index], values[index + 1]]);
    }
    return closed ? [...commands, ['Z']] : commands;
}

function outline(tag, at) {
    switch (tag) {
    case 'rect':
        return rectangle(number(at.x, 0), number(at.y, 0), number(at.width), number(at.height), number(at.rx, 0));
    case 'circle':
        return ellipse(number(at.cx, 0), number(at.cy, 0), number(at.r), number(at.r));
    case 'ellipse':
        return ellipse(number(at.cx, 0), number(at.cy, 0), number(at.rx), number(at.ry));
    case 'line':
        return [['M', number(at.x1, 0), number(at.y1, 0)], ['L', number(at.x2, 0), number(at.y2, 0)]];
    case 'polygon':
        return points(at.points || '', true);
    case 'polyline':
        return points(at.points || '', false);
    case 'path':
        return pathData(at.d || '');
    default:
        return fail();
    }
}

const moved = (commands, dx, dy) => commands.map(([name, ...values]) =>
    [name, ...values.map((value, index) => round(value + (index % 2 === 0 ? dx : dy)))]);

function path(element, style, dx, dy) {
    const fill = element.tag === 'line' || element.tag === 'polyline' ? null : role(style.fill, 'node');
    const stroke = role(style.stroke, 'border');
    const commands = moved(outline(element.tag, element.attributes), dx, dy);
    if ((!fill && !stroke) || commands.length === 0) return null;
    const shape = { type: 'path', commands, fill, stroke };
    if (stroke) shape.width = strokeWidth(style['stroke-width']);
    const dashes = style['stroke-dasharray'];
    if (stroke && dashes && dashes !== 'none') shape.dashes = dashes.trim().split(/[\s,]+/).map((dash) => number(dash));
    return shape;
}

// A text element is one line, or one line per tspan that sets its own position.
function lines(element, style, dx, dy, size) {
    const found = [];
    let current = null;
    const add = (node, own, x, y) => {
        for (const child of node.children) {
            if (child.text !== undefined) {
                if (!current) {
                    current = {
                        type: 'text', x: round(x + dx), y: round(y + dy), text: '',
                        size: own['font-size'] && !own['font-size'].startsWith('var(') ? number(own['font-size']) : size,
                        bold: own['font-weight'] === 'bold' || Number(own['font-weight']) >= 600,
                        italic: own['font-style'] === 'italic',
                        anchor: own['text-anchor'] || 'start', fill: role(own.fill, 'text') || 'text'
                    };
                    found.push(current);
                }
                current.text += child.text;
            } else {
                if (child.tag !== 'tspan') fail();
                const at = child.attributes;
                const starts = at.x !== undefined || at.y !== undefined || at.dy !== undefined;
                if (starts) current = null;
                add(child, inherit(own, at), number(at.x, x), number(at.y, y) + number(at.dy, 0));
            }
        }
    };
    add(element, style, number(element.attributes.x, 0), number(element.attributes.y, 0));
    return found.filter((line) => line.text.trim() !== '');
}

function inherit(style, attributes) {
    const own = { ...style };
    for (const name of INHERITED) if (attributes[name] !== undefined) own[name] = attributes[name];
    return own;
}

function walk(element, style, dx, dy, size, shapes) {
    const own = inherit(style, element.attributes);
    let x = dx;
    let y = dy;
    const transform = element.attributes.transform;
    if (transform !== undefined) {
        const translate = /^translate\(\s*([-\d.e]+)(?:[\s,]+([-\d.e]+))?\s*\)$/.exec(transform) || fail();
        x += number(translate[1]);
        y += number(translate[2], 0);
    }
    if (element.tag === 'text') {
        shapes.push(...lines(element, own, x, y, size));
    } else if (element.tag === 'g' || element.tag === 'svg') {
        for (const child of element.children) if (child.tag) walk(child, own, x, y, size, shapes);
    } else {
        const shape = path(element, own, x, y);
        if (shape) shapes.push(shape);
    }
}

/** `{ width, height, shapes }` of one SVG, with the origin at its top left. */
export function shapesOf(svg) {
    const root = parse(svg);
    const box = (root.attributes.viewBox || '').trim().split(/\s+/).map((value) => number(value));
    if (box.length !== 4 || box[2] <= 0 || box[3] <= 0) fail();
    const shapes = [];
    for (const child of root.children) if (child.tag) walk(child, {}, -box[0], -box[1], 14, shapes);
    if (shapes.length === 0) fail();
    return { width: round(box[2]), height: round(box[3]), shapes };
}
