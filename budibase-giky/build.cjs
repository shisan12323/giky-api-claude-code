const crypto = require("node:crypto");
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const pkg = require("./package.json");
const schema = require("./schema.json");
const output = path.join(__dirname, "dist");
fs.mkdirSync(output, { recursive: true });
const code = fs.readFileSync(path.join(__dirname, "plugin.js"));
fs.writeFileSync(path.join(output, "plugin.min.js"), code);
fs.writeFileSync(path.join(output, "schema.json"), JSON.stringify({
    ...schema,
    version: pkg.version,
    hash: crypto.createHash("sha1").update(code).digest("hex")
}, null, 2));
fs.writeFileSync(path.join(output, "package.json"), JSON.stringify({ ...pkg, main: "plugin.min.js" }, null, 2));
execFileSync("tar", [
    "-C", output, "-czf", path.join(output, `${pkg.name}-${pkg.version}.tar.gz`),
    "schema.json", "package.json", "plugin.min.js"
]);
