"""Readable names for the original Kan script files (og3_*.scx / .msb).

Characters use the zoku tags from docs/character-naming.md (plus hachiman, taishi).

  og3_01yuk10        -> ch01_yukino_10
  og3_00com01        -> ch00_common_01
  og3_03com02_iro    -> ch03_common_02_iroha
  og3_02sak09_1      -> ch02_saki_09_1
  og3_vc_hac01       -> voice_hachiman_01
  og3_vc_xx0100      -> voice_misc_xx0100
  og3_bad00          -> ending_bad_00
  _system, main00..  -> sys_system, sys_main00, ...
  zz, zzz            -> scratch_zz, scratch_zzz
"""
import re

CHARACTERS = {
    'com': 'common',
    'ebi': 'ebina', 'hac': 'hachiman', 'har': 'haruno', 'hya': 'hayama',
    'siz': 'hiratsuka', 'iro': 'iroha', 'ori': 'kaori', 'kyo': 'keika',
    'kom': 'komachi', 'meg': 'meguri', 'sai': 'saika', 'tot': 'saika',
    'sak': 'saki', 'tai': 'taishi', 'tam': 'tamanawa', 'tob': 'tobe',
    'yui': 'yui', 'yuk': 'yukino', 'miu': 'yumiko', 'zai': 'zaimokuza',
}
SYSTEM = {'_mail', '_startup', '_system', '_tips', 'anime', 'clrflg', 'macrosys',
          'macrosys2', 'main00', 'main90', 'mstart'}


def _who(code):
    try:
        return CHARACTERS[code]
    except KeyError:
        raise ValueError('unknown character code %r' % code)


def scene_name(stem):
    """Original file stem (no extension) -> readable name."""
    if stem in SYSTEM:
        return 'sys_' + stem.lstrip('_')
    if stem in ('zz', 'zzz'):
        return 'scratch_' + stem
    m = re.fullmatch(r'og3_bad(\d+)', stem)
    if m:
        return 'ending_bad_' + m.group(1)
    m = re.fullmatch(r'og3_vc_(xx|xy)(\d+)', stem)
    if m:
        return 'voice_misc_%s%s' % m.groups()
    m = re.fullmatch(r'og3_vc_([a-z]+)(\d+)', stem)
    if m:
        return 'voice_%s_%s' % (_who(m.group(1)), m.group(2))
    m = re.fullmatch(r'og3_(\d\d)([a-z]{3})(\d+)(?:_([a-z0-9]+))?', stem)
    if m:
        ch, who, num, sub = m.groups()
        name = 'ch%s_%s_%s' % (ch, _who(who), num)
        if sub:
            name += '_' + (_who(sub) if sub in CHARACTERS else sub)
        return name
    raise ValueError('unrecognised script name %r' % stem)


# Japanese speaker name -> character tag (docs/character-naming.md, plus hachiman and taishi).
SPEAKER_TAGS = {
    '比企谷八幡': 'hachiman', '由比ヶ浜結衣': 'yui', '雪ノ下雪乃': 'yukino',
    '一色いろは': 'iroha', '平塚静': 'hiratsuka', '比企谷小町': 'komachi',
    '戸塚彩加': 'saika', '川崎沙希': 'saki', '葉山隼人': 'hayama',
    '材木座義輝': 'zaimokuza', '雪ノ下陽乃': 'haruno', '川崎京華': 'keika',
    '戸部翔': 'tobe', '三浦優美子': 'yumiko', '海老名姫菜': 'ebina',
    '城廻めぐり': 'meguri', '折本かおり': 'kaori', '玉縄': 'tamanawa',
    '川崎大志': 'taishi',
    # first-name and chat-name variants of the same characters
    'いろは': 'iroha', 'さいか': 'saika', '☆★ゆい★☆': 'yui',
}


def speaker_label(name):
    """'比企谷八幡' -> '比企谷八幡 (hachiman)'. Unknown speakers (ふたり, ？？？, extras) stay as is."""
    tag = SPEAKER_TAGS.get(name)
    return '%s (%s)' % (name, tag) if tag else name
