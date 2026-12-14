"""OpenBot aktarım paketini yalnız izin verilen yedi kaynaktan üretir."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'openbot-transfer.json'
KEYS = ('video', 'kesit', 'risale', 'senaryo', 'stok', 'kurgu')


def build(only=KEYS, profile=None):
    doc = json.loads((ROOT / MANIFEST).read_text(encoding='utf-8'))
    agents = doc['agents']
    if ([a['key'] for a in agents] != list(KEYS) or
            doc['format'] != 'openbot-instance-transfer' or doc['version'] != 1 or
            set(doc) != {'format','version','source','agents','settings','shared','signedIn'} or
            doc['settings'] is not None or doc['shared'] is not None or doc['signedIn'] != []):
        raise ValueError('Aktarım şeması veya profil listesi değişti.')
    if not only or set(only) - set(KEYS) or len(set(only)) != len(only):
        raise ValueError('Benzersiz ve geçerli ajan adları seçin.')
    selected = [a for a in agents if a['key'] in only]
    template = agents[KEYS.index(profile)] if profile else None
    files = {}
    for agent in selected:
        key = agent['key']
        slug = 'video-ekibi-' + key
        path = f'agents/{key}/skills/{slug}'
        if (agent['skills'] != [path] or agent['routines'] != [] or agent['memories'] != []
                or agent['files'] is not None or agent['avatar'] is not None
                or not 0 < len(agent['description']) <= 2000
                or set(agent) != set('key name title description avatarSeed avatarHue avatar provider model reasoningEffort notifications skills files routines memories'.split())):
            raise ValueError(f'Geçersiz profil veya beklenmeyen veri: {key}')
        if template:
            for field in ('provider', 'model', 'reasoningEffort'):
                agent[field] = template[field]
        name = path + '/SKILL.md'
        source = ROOT / name
        if source.resolve() != source:
            raise ValueError(name)
        text = source.read_text(encoding='utf-8')
        if not text.startswith(f'---\nname: {slug}\ndescription: ') or '\n---\n# ' not in text:
            raise ValueError(f'Beceri başlığı hatalı: {name}')
        files[name] = text.encode()
    doc['agents'] = selected
    files[MANIFEST] = (json.dumps(doc, ensure_ascii=False, indent=2)+'\n').encode()
    out = io.BytesIO()
    with ZipFile(out, 'w') as archive:
        for name, data in sorted(files.items()):
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    return out.getvalue()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only', nargs='+', choices=KEYS, default=KEYS, help='Paketlenecek ajanlar')
    parser.add_argument('--profile', choices=KEYS, help='Model ayarları kopyalanacak ajan')
    parser.add_argument('--check', action='store_true', help='Dosyayı değiştirmeden karşılaştır')
    parser.add_argument('--output', type=Path, help='Hedef ZIP yolu')
    args = parser.parse_args()
    custom = args.profile or tuple(args.only) != KEYS
    dest = args.output or ROOT / ('dist/ekibim.zip' if custom else 'video-ekibi.zip')
    if dest.suffix.lower() != '.zip' or (custom and dest.resolve() == ROOT / 'video-ekibi.zip'):
        parser.error('Özel paket için farklı bir .zip yolu kullanın.')
    payload = build(args.only, args.profile)
    if args.check:
        if not dest.is_file() or dest.read_bytes() != payload:
            parser.error('ZIP yok veya kaynaklarla eşleşmiyor. Önce paketi üretin.')
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(payload)
    print(f'{len(args.only)} ajan | {dest} | SHA-256 {hashlib.sha256(payload).hexdigest()}')
