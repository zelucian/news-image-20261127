// Ships the finished front page to the grader's output directory.
//
// draw.py has already printed the image as entry.png; this program only
// moves those bytes into place, then reads the copy back and proves it
// matches, so a truncated or partial write can never pass quietly. It
// takes no input, touches no network and keeps no state: two runs write
// the same bytes, and the digest printed at the end names them.
import * as nodeFs from "node:fs";
import * as nodePath from "node:path";
import * as nodeUrl from "node:url";
import { createHash } from "node:crypto";

const scriptDir = nodePath.dirname(nodeUrl.fileURLToPath(import.meta.url));
const repoImage = nodePath.join(scriptDir, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outImage = nodePath.join(outputDir, "entry.png");

function abort(message: string): never {
  throw new Error(message);
}

if (!nodeFs.existsSync(repoImage)) {
  abort(`entry.png is missing next to main.ts in ${scriptDir}`);
}

nodeFs.mkdirSync(outputDir, { recursive: true });
nodeFs.copyFileSync(repoImage, outImage);

const original = nodeFs.readFileSync(repoImage);
const delivered = nodeFs.readFileSync(outImage);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!delivered.subarray(0, 8).equals(pngMagic)) {
  abort("the copy in the output directory is not a PNG file");
}
if (original.length !== delivered.length || !original.equals(delivered)) {
  abort("the copy in the output directory differs from entry.png");
}

const digest = createHash("sha256").update(delivered).digest("hex");
console.log(`entry.png (${delivered.length} bytes, sha256 ${digest}) copied to ${outImage}`);
