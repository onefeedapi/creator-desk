"""Offline reports for saved OneFeedAPI responses. Python 3.9+, standard library only."""
import argparse
import json
from pathlib import Path
from collections import Counter

def rows(page):
    result = page if isinstance(page, list) else page['data']['items']
    if not isinstance(result, list):
        raise ValueError('Expected an array of records')
    return result

def unique(page):
    seen = set()
    for row in rows(page):
        key = row.get('id') or row.get('url')
        if key and str(key) in seen:
            continue
        if key:
            seen.add(str(key))
        yield row

def report(mode, source):
    if mode == 'rednote':
        results = []
        for note in unique(source):
            metrics = note.get('metrics') or {}
            saves, likes = metrics.get('favorites'), metrics.get('likes')
            ratio = round(100*saves/likes, 2) if saves is not None and likes and likes > 0 else None
            results.append(dict(id=note.get('id'), saves_per_100_likes=ratio))
        return sorted(results, key=lambda r: (r['saves_per_100_likes'] is None, -(r['saves_per_100_likes'] or 0)))
    if mode == 'douyin':
        old = {str(r['id']) for r in unique(source['before']) if r.get('id')}
        return [r for r in unique(source['after']) if r.get('id') and str(r['id']) not in old]
    if mode == 'wechat':
        return [dict(title=r.get('title'),url=r['url'],published_at=r.get('published_at'))
                for r in unique(source) if r.get('url')]
    if mode == 'listening':
        result = {}
        for platform,page in source.items():
            counts = Counter()
            for row in unique(page):
                text = ' '.join(str(row.get(k) or '') for k in ('title','text','content')).casefold()
                counts.update(word for word in ('价格','配送','quality','delivery') if word in text)
            result[platform] = dict(counts)
        return result
    if mode != 'transcript':
        raise ValueError('Unknown report')
    clip = source['data']['item']
    if clip.get('status') == 'processing' or not clip.get('segments'):
        raise ValueError('Wait for a complete transcript before exporting')
    def stamp(seconds):
        if seconds < 0:
            raise ValueError('Negative timestamp')
        hours, rest = divmod(round(seconds*1000),3600000)
        minutes, rest = divmod(rest,60000)
        return f'{hours:02}:{minutes:02}:{rest//1000:02},{rest%1000:03}'
    cues = []
    for n,part in enumerate(clip['segments'],1):
        if part['end'] <= part['start']:
            raise ValueError('Check segment duration')
        cues.append(f"{n}\n{stamp(part['start'])} --> {stamp(part['end'])}\n{part['text']}\n")
    return '\n'.join(cues)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['rednote','douyin','wechat','listening','transcript'])
    parser.add_argument('input',type=Path,nargs='?')
    args=parser.parse_args()
    data=json.loads(args.input.read_text(encoding='utf-8')) if args.input else json.loads(
        Path(__file__).with_name('samples.json').read_text(encoding='utf-8'))[args.mode]
    result=report(args.mode,data)
    print(result if isinstance(result,str) else json.dumps(result,ensure_ascii=False,indent=2))
