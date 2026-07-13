import re, glob
from pathlib import Path

root = Path(r'c:\Users\USER\Desktop\STRYVO')
files = sorted(root.glob('*.html'))
updated = []

for path in files:
    text = path.read_text(encoding='utf-8')
    original = text
    pattern = re.compile(r'(<a\b[^>]*>)(.*?)(</a>)', re.I | re.S)

    def repl(match):
        tag = match.group(1)
        inner = re.sub(r'<[^>]+>', '', match.group(2)).strip()
        close = match.group(3)
        if inner.lower() == 'order now':
            if 'href=' in tag:
                tag = re.sub(r'href="[^"]*"', 'href="ordernow.html"', tag, count=1)
            else:
                tag = tag[:-1] + ' href="ordernow.html"'
            updated.append((path.name, 'Order Now'))
            return tag + match.group(2) + close
        if inner.lower() == 'go to order form':
            if 'href=' in tag:
                tag = re.sub(r'href="[^"]*"', 'href="ordernowform.html"', tag, count=1)
            else:
                tag = tag[:-1] + ' href="ordernowform.html"'
            updated.append((path.name, 'Go to Order Form'))
            return tag + match.group(2) + close
        return match.group(0)

    new_text = pattern.sub(repl, text)
    if new_text != original:
        path.write_text(new_text, encoding='utf-8')

print('UPDATED', len(updated))
for item in updated:
    print(item[0], item[1])
