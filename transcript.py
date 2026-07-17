#!/usr/bin/env python3
import sys
import re
import argparse

BREAK = object()


def strip_tags(text):
    text = re.sub(r'<\d{2}:\d{2}:\d{2}\.\d{3}>', '', text)
    text = re.sub(r'</?c>', '', text)
    text = text.replace('[&nbsp;__&nbsp;]', '[___]')
    return re.sub(r'\s+', ' ', text).strip()


def parse_vtt(stream):
    ts_re = re.compile(r'(\d{2}:\d{2}:\d{2}\.\d{3})\s*-->')
    cues = []
    for block in re.split(r'\n\s*\n', stream.read()):
        lines = block.strip().splitlines()
        for i, line in enumerate(lines):
            m = ts_re.search(line)
            if m:
                text = strip_tags(' '.join(lines[i + 1:]))
                cues.append((m.group(1), text if text else BREAK))
                break
    return cues


def deduplicate(cues):
    if not cues:
        return []
    result = []
    acc = ""
    for ts, text in cues:
        if text is BREAK:
            if acc:
                result.append(BREAK)
                acc = ""
            continue
        if not acc:
            result.append((ts, text))
            acc = text
            continue
        aw, nw = acc.split(), text.split()
        overlap = 0
        for n in range(min(len(aw), len(nw)), 0, -1):
            if aw[-n:] == nw[:n]:
                overlap = n
                break
        new = ' '.join(nw[overlap:])
        if new:
            result.append((ts, new))
            acc += ' ' + new
    return result


def fmt(ts):
    h, m, s = ts.split(':')
    return f"{h}:{m}:{s.split('.')[0]}"


def main():
    p = argparse.ArgumentParser(description='Convert VTT to TXT')
    p.add_argument('-t', action='store_true', help='Prepend timestamps')
    args = p.parse_args()
    lines = []
    for entry in deduplicate(parse_vtt(sys.stdin)):
        if entry is BREAK:
            lines.append('')
        else:
            ts, text = entry
            lines.append(f"[{fmt(ts)}] {text}" if args.t else text)
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
