from pathlib import Path

p = Path("components.html")
s = p.read_text(encoding="utf-8")

old1 = "<p>A real <code>button</code> with <code>aria-expanded</code> controls the panel. Content stays in the DOM, so it is readable without JavaScript. Write the trigger titles as statements, never questions. Used on <strong>Report a pothole</strong> for the \u201cCommon questions\u201d section.</p>"
new1 = "<p>A real <code>button</code> with <code>aria-expanded</code> controls the panel. Content stays in the DOM, so it is readable without JavaScript. Panels are written open and <code>js/components.js</code> collapses every panel on load, so all accordions start closed. Write the trigger titles as statements, never questions. Used on <strong>Report a pothole</strong> for the \u201cCommon questions\u201d section.</p>"

old2 = 'aria-expanded="false" aria-controls="acc-2">Parking and permits</button></h3><div class="accordion__panel" id="acc-2">'
new2 = 'aria-expanded="true" aria-controls="acc-2">Parking and permits</button></h3><div class="accordion__panel" id="acc-2">'

assert old1 in s, "old1 not found"
assert old2 in s, "old2 not found"
s = s.replace(old1, new1).replace(old2, new2)
p.write_text(s, encoding="utf-8")
print("patched")
