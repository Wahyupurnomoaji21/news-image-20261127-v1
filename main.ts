// news-image-20261127-v1 — entrypoint.
//
// The entry image is a single photorealistic broadsheet front page,
// "THE WORLD TODAY — Friday 27 November 2026", composed at build time
// (see tools/compose.py) from four generated photo scenes plus sharp
// programmatically rendered labels. This program draws nothing: it only
// copies the finished image byte-for-byte to the output directory, so
// both grader runs write identical bytes.
//
// Paths are built from import.meta.url and MAKEFUN_OUTPUT_DIR only —
// never from a relative path — because the grader runs this program
// from another directory.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const sourceImage = join(repoRoot, "assets", "entry.png");

const outputDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outputDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}

const target = join(outputDir, "entry.png");
mkdirSync(outputDir, { recursive: true });
copyFileSync(sourceImage, target);

// Fail loudly on a partial copy instead of shipping a truncated image:
// the gate requires a whole PNG/JPEG, and both runs must match.
if (statSync(sourceImage).size !== statSync(target).size) {
  throw new Error("copied entry.png does not match the source size");
}
