// Entry point for the news-image-20261127 competition.
// The front page itself is drawn ahead of time by draw.py and shipped as
// entry.png; this program's whole job is to place those exact bytes in the
// output directory the grader points at, so both grading runs agree.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

// Fail loudly rather than write nothing: a missing source image means the
// repository snapshot is incomplete, and a clear error beats a silent pass.
if (!existsSync(source)) {
  throw new Error(`entry.png not found beside main.ts in ${here}`);
}

mkdirSync(targetDir, { recursive: true });
copyFileSync(source, join(targetDir, "entry.png"));
