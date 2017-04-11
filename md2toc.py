#!/usr/bin/python

from sys import argv
import re

HEADER = re.compile(r'^(?P<level>[#]+)\s+(?P<title>.*)$')
NONLETTER = re.compile(r'[^\w -]+')
EXTLINK = re.compile(r'\[([^\]]*)\]\([^)]*\)')

for fn in argv[1:]:
    f = open(fn)
    echo = True
    headers = []
    lines = []
    for line in f:
        line = line.strip()
        if line.startswith('# Table of Contents'):
            echo = False
            continue
        if echo:
            lines.append(line)
        m = HEADER.match(line)
        if m is None:
            continue
        if not echo:
            echo = True
            lines.append(line)
        level = (len(m.group('level')) - 1)
        title = EXTLINK.sub('\\1', m.group('title'))
        anchor = NONLETTER.sub('', title).lower().replace(' ', '-')
        headers.append((level, title, anchor))
    f.close()
    f = open(fn, 'w')
    f.write('# Table of Contents\n\n')
    for level, title, anchor in headers:
        f.write('%s* [%s](#%s)\n' % (('  '*level), title, anchor))
    f.write('\n\n')
    for line in lines:
        f.write('%s\n' % line)
    f.close()
