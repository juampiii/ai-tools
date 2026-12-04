'use strict';
// Characters that a person does not see: control, format, direction, tag and other
// ignorable code points. Properties only, so no invisible character lives in this file.
const INVISIBLE = /[\p{Cc}\p{Cf}\p{Zl}\p{Zp}\p{Default_Ignorable_Code_Point}]/u;
const ALLOWED = new Set([0x09, 0x0A, 0xFE0E, 0xFE0F]); // tab, newline, emoji variation
const JOINERS = new Set([0x200C, 0x200D]);
// Joiners are real text between two visible non-ASCII characters (emoji, Persian).
const joins = char => char !== undefined && char.codePointAt(0) > 0x7F && (!INVISIBLE.test(char) || ALLOWED.has(char.codePointAt(0)));
function isHidden(char, index, chars) {
  const code = char.codePointAt(0);
  if (!INVISIBLE.test(char) || ALLOWED.has(code)) return false;
  return !(JOINERS.has(code) && joins(chars[index - 1]) && joins(chars[index + 1]));
}
const stripBom = value => (value.charCodeAt(0) === 0xFEFF ? value.slice(1) : value);
const normalise = value => stripBom(String(value)).replace(/\r\n/g, '\n');
const hasHidden = value => [...value].some(isHidden);
const visible = char => `<U+${char.codePointAt(0).toString(16).toUpperCase().padStart(4, '0')}>`;
// Text of others is shown whole, comments included.
const clean = value => [...normalise(value ?? '').replace(/\r/g, '\n')].map((c, i, all) => (isHidden(c, i, all) ? visible(c) : c)).join('');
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
