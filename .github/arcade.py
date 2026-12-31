import json
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET


def save(name, height, body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="960" height="{height}"><rect width="100%" height="100%" fill="#10142b"/>{body}</svg>'
    ET.fromstring(svg)
    Path(f'art/{name}.svg').write_text(svg, encoding='utf8')


stats = '<g font-family="monospace" font-size="21" font-weight="bold" fill="#fff2cb"><text x="32" y="38">PLAYER 01</text><text x="813" y="38">LVL. MAX</text>'
for i, (label, value) in enumerate([('HP',57),('SANITY',14),('ENERGY',78),('SLEEP',0),('CAFFEINE',100),('API BUDGET',3)]):
    x, y = 32+470*(i%2), 77+40*(i//2)
    color = '#65f2c0' if value>20 else '#ff9168'
    stats += f'<text x="{x}" y="{y}">{label}</text><text x="{x+365}" y="{y}">{value}%</text>'
    stats += f'<rect x="{x+144}" y="{y-16}" width="200" height="16" fill="#393765"/><rect x="{x+144}" y="{y-16}" width="{value*2}" height="16" fill="{color}"><animate attributeName="width" from="0" to="{value*2}" dur="1s"/></rect>'
    for j in range(1,10):
        stats += f'<rect x="{x+143+20*j}" y="{y-16}" width="3" height="16" fill="#10142b"/>'
save('stats',183,stats+'</g>')

query = 'query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionLevel weekday}}}}}}'
data = json.loads(subprocess.check_output(['gh','api','graphql','-f','query='+query,'-f','login=vinhquyen']))
weeks = data['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
assert 52 <= len(weeks) <= 54
colors = dict(zip('NONE FIRST_QUARTILE SECOND_QUARTILE THIRD_QUARTILE FOURTH_QUARTILE'.split(), ['#272942','#354379','#526bae','#419ea8','#65f2c0']))
board = path = ''
for i, week in enumerate(weeks):
    x = 480 - len(weeks)*8 + i*16
    for day in week['contributionDays']:
        y = 18+day['weekday']*16
        board += f'<rect x="{x}" y="{y}" width="13" height="13" fill="{colors[day["contributionLevel"]]}"/>'
    path += f'{"M" if not i else "L"}{x} {18+96*(i%2)}V{18+96*(1-i%2)}'
for i in range(6,-1,-1):
    color = '#fff2cb' if not i else '#ff9168'
    eyes = '<path d="M2 3h3v3H2zM8 3h3v3H8z" fill="#10142b"/>' if not i else ''
    board += f'<g><rect width="13" height="13" fill="{color}"/>{eyes}<animateMotion path="{path}" dur="32s" begin="{-32+i*.087}s" repeatCount="indefinite"/></g>'
save('crawler',145,board)
