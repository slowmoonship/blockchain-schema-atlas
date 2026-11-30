// Native Graphviz with system font metrics. Rendering does not require a browser.
const {createHash} = require("node:crypto");
const {execFileSync} = require("node:child_process");
const fs = require("node:fs/promises");
const path = require("node:path");
const {createRequire} = require("node:module");

async function main() {
  const tools = process.env.ATLAS_GRAPHVIZ_HOME;
  if (!tools) throw new Error("ATLAS_GRAPHVIZ_HOME must point to the local renderer environment");
  const local = createRequire(path.join(path.resolve(tools), "package.json"));
  const {Resvg} = local("@resvg/resvg-js");
  const dot = process.env.ATLAS_DOT || "dot";
  const directory = path.join(__dirname, "..", "diagrams", "modeling");
  const sha = value => createHash("sha256").update(value).digest("hex");
  const samples = process.env.ATLAS_RENDER_PREVIEWS;
  if (samples) await fs.mkdir(samples, {recursive: true});
  const files = [];
  for (const file of (await fs.readdir(directory)).filter(x => x.endsWith(".dot")).sort()) {
    const source = await fs.readFile(path.join(directory, file), "utf8");
    const svg = execFileSync(dot, ["-Tsvg"], {input: source, encoding: "utf8", maxBuffer: 8 * 1024 * 1024});
    const nodeCount = [...svg.matchAll(/class="node"/g)].length;
    const edgeCount = [...svg.matchAll(/class="edge"/g)].length;
    const raster = new Resvg(svg, {
      fitTo: {mode: "width", value: 1400},
      font: {defaultFontFamily: "Noto Sans CJK SC", loadSystemFonts: true},
    }).render();
    if (nodeCount < 2 || edgeCount < 1 || raster.width <= 0 || raster.height <= 0) {
      throw new Error("Missing image geometry or connected model: " + file);
    }
    await fs.writeFile(path.join(directory, file.replace(/\.dot$/, ".svg")), svg);
    if (samples) await fs.writeFile(path.join(samples, file.replace(/\.dot$/, ".png")), raster.asPng());
    files.push({file, source_sha256: sha(source), svg_sha256: sha(svg),
      node_count: nodeCount, edge_count: edgeCount, raster_width: raster.width, raster_height: raster.height});
  }
  let renderer = "Graphviz";
  try {
    const {spawnSync} = require("node:child_process");
    const version = spawnSync(dot, ["-V"], {encoding: "utf8"});
    if (version.status !== 0) throw new Error(version.stderr);
    renderer = version.stderr.trim() || version.stdout.trim();
  } catch (error) {
    throw new Error("Cannot identify Graphviz renderer", {cause: error});
  }
  const receipt = {renderer, rasterizer: "resvg", files};
  await fs.writeFile(path.join(directory, "render_manifest.json"), JSON.stringify(receipt, null, 2) + "\n");
  console.log("Rendered and rasterized", files.length, "SVG models");
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
