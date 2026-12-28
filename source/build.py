"""Puts the game source, cars, models and menu pictures together into ../index.html. Run: python source/build.py"""
import base64
from pathlib import Path
here = Path(__file__).parent
page = (here / 'game.html').read_text(encoding='utf8')
for mark, name in (('__CARS__', 'cars.gz'), ('__PROPS__', 'props.gz')):
    assert page.count(mark) == 1
    page = page.replace(mark, base64.b64encode((here / name).read_bytes()).decode())
assert page.count('__MENU__') == 1
page = page.replace('__MENU__', (here / 'menu.json').read_text(encoding='utf8'))
(here.parent / 'index.html').write_text(page, encoding='utf8', newline='\n')
print('built index.html')
