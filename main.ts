// Entry point for the news-image-20261127 competition.
// The front page itself is drawn ahead of time by draw.py and shipped as
// entry.png; this program's whole job is to place those exact bytes in the
// output directory the grader points at, then read the copy back and check
// it byte for byte, so both grading runs agree — and so a truncated copy
// can never pass silently. No network, no clock, no randomness.
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(targetDir, "entry.png");

// Fail loudly rather than write nothing: a missing source image means the
// repository snapshot is incomplete, and a clear error beats a silent pass.
if (!existsSync(source)) {
  throw new Error(`entry.png not found beside main.ts in ${here}`);
}

mkdirSync(targetDir, { recursive: true });
copyFileSync(source, target);

// The grader runs this program twice and demands identical bytes: prove
// the copy landed whole before reporting success.
const written = readFileSync(target);
const expected = readFileSync(source);
if (!written.equals(expected)) {
  throw new Error("copied entry.png does not match the repository copy");
}
console.log(`entry.png (${written.length} bytes) written to ${target}`);
