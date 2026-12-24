import io, sys
edits = {
    'components.html': [
        ('<p>One structure, three copy variants (\u201cNot sure where to start?\u201d, \u201cCan\'t find what you need?\u201d, \u201cNeed help?\u201d).</p>',
         '<p>One structure, three copy variants: \u201cIf you need help to access a service\u201d, \u201cIf you need help to find a service\u201d and \u201cIf you cannot find what you need\u201d. The title is a statement, not a question. Use a question only when an input follows it, such as \u201cIs this page useful?\u201d.</p>'),
        ('<h2>Need help?</h2>', '<h2>If you need help to access a service</h2>'),
    ],
    'index.html': [
        ('Change only the body region.</li></ol></section>',
         'Change only the body region.</li><li>Write headings, section names and callouts as statements. Use a question only when an input follows it, such as \u201cIs this page useful?\u201d with Yes and No buttons.</li></ol></section>'),
    ],
}
for path, pairs in edits.items():
    s = io.open(path, encoding='utf-8').read()
    for old, new in pairs:
        if old not in s:
            sys.exit('missing in ' + path + ': ' + old[:60])
        s = s.replace(old, new, 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
print('patched ok')
