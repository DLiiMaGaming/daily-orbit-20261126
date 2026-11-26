// THE DAILY ORBIT — Thursday 26 November 2026.
// A make.fun news-image entry (Node 22, standard library only).
// The program copies the front page this repository holds to /output/entry.png.
// It takes no input, reads no network, and writes the same bytes every run.
//
// Run it outside the grader with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
