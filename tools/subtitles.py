"""Sahne zamanlarını denetler ve her sahne için bir SRT kaydı üretir."""
import argparse
import json
import math
from pathlib import Path


def millis(value):
    if type(value) not in (float, int) or not 0 <= value < 360000 or not math.isfinite(value):
        raise ValueError('Süre saniye olarak 0 ile 360000 arasında olmalı.')
    return round(value * 1000)


def stamp(ms):
    hours, rest = divmod(ms, 3600000)
    minutes, rest = divmod(rest, 60000)
    seconds, fraction = divmod(rest, 1000)
    return f'{hours:02}:{minutes:02}:{seconds:02},{fraction:03}'


def render(plan):
    if not isinstance(plan, dict) or not isinstance(plan.get('scenes'), list) or not plan['scenes']:
        raise ValueError('scenes boş olmayan bir liste olmalı.')
    last = 0
    blocks = []
    for i, row in enumerate(plan['scenes'], 1):
        if not isinstance(row, dict) or row.get('id') != i:
            raise ValueError(f'Sahne numarası {i} olmalı.')
        start, end = millis(row.get('start_sec')), millis(row.get('end_sec'))
        line = row.get('text')
        if start != last or end <= start:
            raise ValueError(f'Sahne {i} için boşluk, çakışma veya geçersiz süre var.')
        if not isinstance(line, str) or not line.strip() or '-->' in line:
            raise ValueError(f'Sahne {i} için altyazı metnini kontrol edin.')
        blocks.append(f'{i}\n{stamp(start)} --> {stamp(end)}\n{" ".join(line.split())}\n')
        last = end
    if last != millis(plan.get('duration_sec')):
        raise ValueError('Son sahne hedef sürede bitmiyor.')
    return '\n'.join(blocks)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() != '.srt' or args.input.resolve() == args.output.resolve():
        parser.error('Çıktı için ayrı bir .srt dosyası seçin.')
    try:
        result = render(json.loads(args.input.read_text(encoding='utf-8')))
        args.output.parent.mkdir(exist_ok=True, parents=True)
        args.output.write_text(result, encoding='utf-8')
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(args.output)
