const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const html = fs.readFileSync(path.join(__dirname, "..", "whenlast.html"), "utf8");
const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)];
assert.equal(scripts.length, 1, "Expected one embedded script");
const [, attributes, script] = scripts[0];
assert.doesNotMatch(attributes, /\bsrc\s*=/i, "Standalone HTML cannot load a script");
new vm.Script(script, { filename: "whenlast.html (embedded script)" });

const localeDeclaration = script.match(/\bconst locales\s*=\s*(\[[^\]]*\]);/);
assert.ok(localeDeclaration, "Locale order is missing");
assert.deepEqual(JSON.parse(localeDeclaration[1]), ["en", "mr", "hi"]);

const dictionary = script.match(/\bconst messages\s*=\s*(\{[\s\S]+?\n\s*\});/);
assert.ok(dictionary, "Message dictionary is missing");
const messages = vm.runInNewContext(`(${dictionary[1]})`, {}, { timeout: 1000 });
const placeholders = (text) => [...text.matchAll(/\{\w+\}/g)].map(([match]) => match).sort();
for (const [key, translations] of Object.entries(messages)) {
  assert.ok(Array.isArray(translations) && translations.length === 3, `Expected three translations for ${key}`);
  for (const translation of translations) {
    assert.ok(typeof translation === "string" && translation.trim(), `Empty translation for ${key}`);
    assert.deepEqual(placeholders(translation), placeholders(translations[0]), `Placeholder mismatch for ${key}`);
  }
}

const markup = html.replace(scripts[0][0], "");
const markupKeys = [...markup.matchAll(/data-(?:text|label|placeholder)="([^"]+)"/g)];
const scriptKeys = [...script.matchAll(/\bt\(\s*["'](\w+)["']/g)];
assert.ok(markupKeys.length && scriptKeys.length, "Expected localized markup and script calls");
for (const [, key] of [...markupKeys, ...scriptKeys]) {
  assert.ok(Object.hasOwn(messages, key), `Missing message key: ${key}`);
}
console.log(`Inline JavaScript and ${Object.keys(messages).length} English, Marathi and Hindi message entries verified.`);
