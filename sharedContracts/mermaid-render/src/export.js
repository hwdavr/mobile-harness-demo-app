// The shared file: plain SVG written from the drawn shapes, in the light colors the app passes, on its background. It
// can hold only a rectangle, paths and text, so no link, style sheet, script or outside reference can reach it.

const ROLES = ['background', 'node', 'border', 'line', 'text'];

const escape = (text) => text
    // Characters XML 1.0 does not allow are left out.
    .replace(/[^\t\n\r\u0020-\uD7FF\uE000-\uFFFD\u{10000}-\u{10FFFF}]/gu, '')
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export function paletteFrom(json) {
    const given = JSON.parse(json);
    for (const name of ROLES) {
        if (!/^#[0-9a-fA-F]{6}$/.test(given[name])) throw new Error('unreadable palette');
    }
    return given;
}

export function svgOf({ width, height, shapes }, palette) {
    const body = shapes.map((shape) => {
        if (shape.type === 'text') {
            const weight = shape.bold ? ' font-weight="bold"' : '';
            const style = shape.italic ? ' font-style="italic"' : '';
            return `<text x="${shape.x}" y="${shape.y}" font-size="${shape.size}" text-anchor="${shape.anchor}"` +
                ` fill="${palette[shape.fill]}"${weight}${style}>${escape(shape.text)}</text>`;
        }
        const data = shape.commands.map((command) => command.join(' ')).join(' ');
        const fill = shape.fill ? palette[shape.fill] : 'none';
        const stroke = shape.stroke ? ` stroke="${palette[shape.stroke]}" stroke-width="${shape.width}"` : '';
        const dashes = shape.dashes ? ` stroke-dasharray="${shape.dashes.join(' ')}"` : '';
        return `<path d="${data}" fill="${fill}"${stroke}${dashes}/>`;
    }).join('');
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}"` +
        ` viewBox="0 0 ${width} ${height}" font-family="Arimo, Arial, Helvetica, sans-serif">` +
        `<rect width="${width}" height="${height}" fill="${palette.background}"/>${body}</svg>`;
}
