// SPDX-License-Identifier: MulanPSL-2.0
import { createHash } from "node:crypto"
import { execFileSync } from "node:child_process"
import { mkdirSync, readFileSync, symlinkSync, copyFileSync, readdirSync } from "node:fs"
import { join, relative, dirname, resolve } from "node:path"

const [sources, manifest] = process.argv.slice(2)
const lock = JSON.parse(readFileSync("bun.lock", "utf8").replace(/,(\s*[}\]])/g, "$1"))
for (const [path, pkg] of Object.entries(lock.workspaces)) {
  if (!path || !pkg.name) continue
  const link = join("node_modules", pkg.name)
  mkdirSync(dirname(link), { recursive: true })
  symlinkSync(relative(dirname(link), path), link)
}

for (const line of readFileSync(manifest, "utf8").trimEnd().split("\n")) {
  const [key, full, archive, role] = line.split("\t")
  const entry = lock.packages[key === "esbuild" ? "@opencode/legacy/wrangler/esbuild" : key]
  if (entry[0] !== full) throw new Error("Unpinned dependency " + key)
  const tarball = join(sources, archive)
  const [hash, expected] = entry.at(-1).split("-")
  const actual = createHash(hash).update(readFileSync(tarball)).digest("base64")
  if (actual !== expected) throw new Error("Integrity mismatch for " + full)

  const names = key.match(/@[^/]+\/[^/]+|[^/]+/g)
  const dir = resolve("node_modules", names.join("/node_modules/"))
  mkdirSync(dir, { recursive: true })
  execFileSync("tar", ["-xf", tarball, "--strip-components=1", "-C", dir])
  const patch = lock.patchedDependencies[full]
  if (patch) execFileSync("patch", ["--batch", "--fuzz=0", "-p1", "-i", resolve(patch)], { cwd: dir })

  if (role !== "runtime") continue
  const notices = join("notices", full.replaceAll("/", "-"))
  mkdirSync(notices, { recursive: true })
  for (const file of readdirSync(dir, { withFileTypes: true })) {
    if (file.isFile() && /^(licen[cs]e|copying|notice|copyright|third[-_]party)/i.test(file.name)) {
      copyFileSync(join(dir, file.name), join(notices, file.name))
    }
  }
}
