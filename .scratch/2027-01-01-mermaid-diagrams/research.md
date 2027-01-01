# Research — Mermaid renderer

Trial on 2027-01-01, on macOS only. Nothing ran in the apps or on a device.

- **Packages**: `@mermaid-js/mermaid-base`, `diagram-flowchart`, `diagram-sequence`, `diagram-class`, `diagram-state`, all 13.0.0, MIT. 13.0.0 was published on 2026-12-16.
- **Size**: one minified script of 934,648 bytes, 337,301 bytes gzipped.
- **Engines**: ran in a `JSContext` and in V8 with no browser or Node globals. The ten diagrams that rendered in both gave byte-identical SVG.
- **Speed in JavaScriptCore on a Mac**: 41 ms to load; 19 ms for a 128-node, 127-edge flowchart; 5 ms or less for the small ones.
- **Errors**: broken source is rejected as `SYNTAX`, an unregistered type as `UNSUPPORTED_DIAGRAM`, and more than 256 edges or 16,384 characters as `LIMIT` when those limits are set.
- **Security**: by default a `click` link stays in the SVG. With `securityLevel: stricter` the external link was removed, HTML labels were written as text, and the diagram could not change the security level.
- **Drawing**: the SVG uses CSS variables. After resolving them, no variable, link or external URL was left in the nine diagrams tried in light and dark. The six drawn use only `g`, `rect`, `circle`, `line`, `path` (M, L, A, Z), `polygon`, `text` and `tspan`.
- **`tspan` positions**: class names carry their position on `tspan`; macOS's built-in SVG drawing ignored it and misplaced them.
- **Theme**: dark text needs `actorTextColor`, `classText` and `stateLabelColor` set as well as the general colors.
- **Not covered**: Android's JavaScript sandbox, iOS devices, phone speed, memory use, and long labels.
