import io, sys
path = 'components.html'
s = io.open(path, encoding='utf-8').read()
old = 'Used on <strong>Report a pothole</strong> for the \u201cCommon questions\u201d section.</p>'
new = 'Write the trigger titles as statements, never questions. Used on <strong>Report a pothole</strong> for the \u201cCommon questions\u201d section.</p>'
if old not in s:
    sys.exit('missing')
io.open(path, 'w', encoding='utf-8', newline='').write(s.replace(old, new, 1))
print('patched ok')
