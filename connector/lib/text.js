'use strict';
// Control and direction characters that can hide or reorder what a person reads
// (code point ranges, so no invisible character lives in this file).
const HIDDEN = [[0x00, 0x08], [0x0B, 0x1F], [0x7F, 0x9F], [0x200B, 0x200F], [0x2028, 0x202E], [0x2060, 0x2069], [0xFEFF, 0xFEFF]];
const isHidden = char => HIDDEN.some(([from, to]) => char.codePointAt(0) >= from && char.codePointAt(0) <= to);
const stripBom = value => (value.charCodeAt(0) === 0xFEFF ? value.slice(1) : value);
const normalise = value => stripBom(String(value)).replace(/\r\n/g, '\n');
const hasHidden = value => [...value].some(isHidden);
const clean = value => [...normalise(value ?? '').replace(/\r/g, '\n').replace(/<!--[\s\S]*?-->/g, '')].filter(c => !isHidden(c)).join('');
// Every line of text that is not ours is marked, so it cannot pass as part of the report.
const quote = value => clean(value).split('\n').map(line => `| ${line}`).join('\n');
const oneLine = value => clean(value).replace(/\s*\n\s*/g, ' ');

// Lines of `before` that `after` no longer has, counting repeated lines.
function removedLines(before, after) {
  const left = new Map();
  for (const line of normalise(after).split('\n')) left.set(line, (left.get(line) || 0) + 1);
  return normalise(before).split('\n').filter(line => {
    if (!line.trim()) return false;
    const count = left.get(line) || 0;
    if (count) { left.set(line, count - 1); return false; }
    return true;
  });
}

module.exports = { stripBom, hasHidden, normalise, clean, quote, oneLine, removedLines };
