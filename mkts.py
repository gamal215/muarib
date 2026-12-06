import io
js = io.open('/downloads/muarib2/engine.js', encoding='utf-8').read()
tail_start = js.index("if(typeof module !== 'undefined' && module.exports){")
ts = js[:tail_start] + "export { answer, irab, lookup, normalize };\nexport const WORD_COUNT = WORDS.length;\nexport const RULE_COUNT = RULES.length;\nexport const VERSE_COUNT = VERSES.length;\n"
if not ts.startswith('// @ts-nocheck'):
    ts = '// @ts-nocheck\n' + ts
io.open('/downloads/muarib-file/src/engine.ts', 'w', encoding='utf-8').write(ts)
print('engine.ts written', len(ts))
