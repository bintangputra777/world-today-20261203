// world-today-20261203 — entrypoint for make.fun's
// "Sum up 3 December's world news in one image" bounty (news-image-20261203).
//
// The front page is rendered ahead of time by scripts/render.py and shipped
// in this repository as assets/entry.png. At judge time this program makes
// no network calls and does no drawing: it copies the shipped PNG to the
// output directory and checks the copy's SHA-256 against the original, so
// the two grader runs write byte-identical files.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from "node:crypto";
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const shippedImage = join(repoRoot, "assets", "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outputImage = join(outputDir, "entry.png");

const MAX_IMAGE_BYTES = 1_048_576; // the gate's 1 MiB cap
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function sha256Of(path: string): string {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

function checkShippedImage(path: string): void {
  const bytes = readFileSync(path);
  const signatureMatches = PNG_SIGNATURE.every(
    (expected, i) => bytes[i] === expected,
  );
  if (!signatureMatches) {
    throw new Error("assets/entry.png does not start with a PNG signature");
  }
  if (bytes.length > MAX_IMAGE_BYTES) {
    throw new Error(
      `assets/entry.png is ${bytes.length} bytes, over the 1 MiB limit`,
    );
  }
  // The IHDR chunk follows the 8-byte signature: width and height are the
  // big-endian uint32s at offsets 16 and 20. The gate caps both at 1024.
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    throw new Error(
      `assets/entry.png is ${width}x${height}, over the 1024x1024 limit`,
    );
  }
}

mkdirSync(outputDir, { recursive: true });
checkShippedImage(shippedImage);
copyFileSync(shippedImage, outputImage);

const shippedHash = sha256Of(shippedImage);
const outputHash = sha256Of(outputImage);
if (shippedHash !== outputHash) {
  throw new Error(
    `copy mismatch: shipped ${shippedHash} != output ${outputHash}`,
  );
}

console.log(
  `Wrote ${outputImage} (${statSync(outputImage).size} bytes, sha256 ${outputHash})`,
);
