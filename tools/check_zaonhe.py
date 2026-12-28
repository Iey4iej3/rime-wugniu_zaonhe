"""Compile the split dictionary in isolation and check Rime's decoded entries."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from build_zaonhe import NAME, ROOT, WORD_ONLY, build


def entries(source):
    for line in source.split('...\n',1)[1].splitlines():
        if line and not line.startswith('#'):
            yield (line.split('\t')+[''])[:2]


def check_spellings(path, syllables):
    # A blank first column continues the preceding input spelling.
    if not path.exists():
        return  # Some librime builds only emit the binary prism.
    full = set()
    for line in path.read_text(encoding='utf8').splitlines():
        key, code, kind, *_ = line.split('\t')
        if key:
            spelling = key
        if kind == '-':
            full.add((spelling, code))
    pairs = {'mh':'m', 'nh':'n', 'lh':'l', 'kn':'gn', 'nk':'ng'}
    aliases = {(pairs[s[:2]] + s[2:], s) for s in syllables if s[:2] in pairs}
    extra = {(key, code) for key, code in full if key != code} - aliases
    if extra:
        raise ValueError(f'unexpected alternate spellings: {sorted(extra)}')
    for alias, code in aliases:
        if (alias, code) not in full or (code, code) not in full or (code, alias) in full:
            raise ValueError(f'expected one-way spelling {alias} for {code}')
    print(f'Rime verified {len(aliases)} nasal and lateral spellings.')


def check(shared):
    outputs = build()
    with TemporaryDirectory(prefix='zaonhe-') as tmp:
        base = Path(tmp)
        stage = base/'build'
        stage.mkdir()
        for filename, text in outputs.items():
            if (ROOT/filename).read_bytes() != text.encode():
                raise ValueError(f'generated file out of date: {filename}')
            (base/filename).write_bytes(text.encode())
        subprocess.run(['rime_deployer','--compile',NAME+'.schema.yaml',base,shared,stage],
                       check=True,cwd=base)
        subprocess.run(['rime_table_decompiler',stage/(NAME+'.table.bin'),'decoded'],
                       check=True,cwd=base)
        expected = defaultdict(set)
        actual = defaultdict(set)
        for filename, text in outputs.items():
            if filename.endswith('.dict.yaml'):
                for word, code in entries(text):
                    expected[word].add(code)
        for word, code in entries((base/'decoded').read_text(encoding='utf8')):
            if word in expected or len(word)==1:
                actual[word].add(code)
        check_spellings(stage/(NAME+'.prism.txt'),
                        {s for w in expected if len(w)==1 for s in expected[w]})
        for word, codes in expected.items():
            if not actual[word] or (codes-{''}) - actual[word]:
                raise ValueError(f'missing {word} {codes-actual[word]}')
            if len(word)==1 and actual[word]!=codes:
                raise ValueError(f'unexpected codes for {word}: {actual[word]-codes}')
        with (ROOT/'tools/readings.tsv').open(encoding='utf8') as f:
            removed = {(r['字'],r['原码']) for r in csv.DictReader(f,delimiter='\t')}
        removed -= {('阿','aq'),('拉','laq')}
        for word,codes in actual.items():
            for code in codes:
                stale = removed.intersection(zip(word,code.split()))
                stale.difference_update(WORD_ONLY.get(word, ()))
                if stale:
                    raise ValueError(f'obsolete reading: {word} {code}')
        for word, codes in {**{c:{'gniu'} for c in '娛寓虞愚遇'},
                            '日元':{'zeq yoe'}, '日圓':{'zeq yoe'}, '美元':{'mhe yoe'},
                            '刮':{'kuaeq'}, '辣':{'laeq'}, '刮破':{'kuaeq phu'},
                            '赤刮辣新':{'tshaq kuaq laq sin'},
                            '甲':{'ciaeq'}, '腳':{'ciaq'}, '甲子':{'ciaeq tsy'},
                            '甲魚':{'ciaq ng'}, '花甲':{'ho ciaq'},
                            '一個花甲':{'iq ku ho ciaq','iq gheq ho ciaq'},
                            '摑':{'kuaeq'}, '虢':{'kuaq'}, '挖':{'uaeq'},
                            '捏':{'gniaeq'}, '箬':{'gniaq'}, '滑':{'waeq'}, '劃':{'waq'},
                            '擴':{'khoq'}, '擴大':{'khoq du'}, '擴闊':{'khoq khueq'},
                            '元':{'gnioe','yoe'}, '寓於':{'gniu yu'}, '窟':{'khueq'}, '拙':{'tseq'}, '帕':{'phaq'},
                            '濕':{'saq','seq'}, '溼':{'saq','seq'}}.items():
            if actual[word] != codes:
                raise ValueError(f'expected {word} {codes}, got {actual[word]}')
        for word, codes in {
            **{c:{'vu'} for c in '侮婺嫵武毋無蕪霧騖鵡鶩巫戊婦腐務舞撫'},
            **{c:{'maon','vaon'} for c in '妄忘望朢'},
            '亡':{'maon','vaon','vu'}, '網':{'maon'}, '傅':{'fu','vu'},
            '王':{'waon'}, '胡':{'wu'}, '帷':{'vi'}, '鳳':{'bon','von'},
            '師傅':{'sy vu'}, '燒飯師傅':{'sau ve sy vu'}, '傅雷':{'fu le'},
            '忘記心':{'maon ci sin'}, '失望':{'seq vaon'}, '亡命':{'vaon min'},
            '戊午':{'vu wu'}, '毋忘':{'vu vaon'}, '撫背':{'vu pe'},
        }.items():
            if actual[word] != codes:
                raise ValueError(f'v/w: {word} {actual[word]} != {codes}')
        for word,codes in {
            '蛆': {'tshi'}, '婿': {'si','siu'}, '女婿': {'gniu si','gniu siu'},
            '嚼蛆': {'ziaq tshi'}, '拱蛆': {'kon tshi'}, '摸蛆': {'moq tshi'},
            '白嚼蛆': {'baq ziaq tshi'},
        }.items():
            if actual[word] != codes:
                raise ValueError(f'i/iu: {word} {actual[word]} != {codes}')
        for word,codes in {
            '牡': {'mu','meu'}, '浮': {'veu','vu'}, '矛': {'meu','mau'},
            '蜉': {'veu'}, '桴': {'veu'}, '茂': {'meu'}, '貿': {'meu'},
            '浮生': {'veu sen'}, '長矛': {'zan meu'},
            '茂盛': {'meu zen'}, '貿易': {'meu yiq'},
        }.items():
            if actual[word] != codes:
                raise ValueError(f'流摄: {word} {actual[word]} != {codes}')
        single_codes = {**dict.fromkeys('如茹儒濡蠕汝乳孺', 'zy'),
                        '揉': 'zeu', '蹂': 'zeu', '刃': 'zen', '卻': 'chiaq'}
        for char, code in single_codes.items():
            if actual[char] != {code}:
                raise ValueError(f'unexpected readings for {char}: {actual[char]}')
        for word in expected:
            for i, char in enumerate(word):
                if char in single_codes and {code.split()[i] for code in actual[word]} != {single_codes[char]}:
                    raise ValueError(f'unexpected {char} reading: {word} {actual[word]}')
        if '确' in actual or actual['確'] != {'chioq'}:
            raise ValueError('expected only 確 chioq before simplification')
        if actual['覺'] != {'kau','ciau','koq','cioq'}:
            raise ValueError(f"unexpected readings for 覺: {actual['覺']}")
        for word in ('列確','準確率','確乎','確也','確信','確如','確應','確然','確系'):
            if {code.split()[word.index('確')] for code in actual[word]} != {'chioq'}:
                raise ValueError(f'unexpected 確 reading: {word} {actual[word]}')
        for word in ('撮','猝','黜'):
            if actual[word] != {'tsheq'}:
                raise ValueError(f'expected only tsheq: {word} {actual[word]}')
        for word, prefix in [('黑黜黜','heq'), ('暗黜黜','oe')]:
            if actual[word] != {prefix+' tsheq tsheq'}:
                raise ValueError(f'unexpected readings for {word}: {actual[word]}')
        for word in ('域','罭','蜮','棫'):
            if actual[word] != {'yoq'}:
                raise ValueError(f'雨逼切: {word} {actual[word]}')
        for word in ('疫','役'):
            if actual[word] != {'yoq'}:
                raise ValueError(f'營隻切: {word} {actual[word]}')
        for word in ('菊','鞠','掬','翠菊','蟹菊','鞫'):
            finals = {code.split()[-1] for code in actual[word]}
            target = {'cioq'} if word=='鞫' else {'cioq','ciuq'}
            if finals != target:
                raise ValueError(f'居六切 exception: {word} {actual[word]}')
        for word,code in [('煙','ie'),('衣','i'),('八百塊','paeq paq khue'),
                          ('阿拉','aq laq'),('阿哥','aeq ku'),('宣言','sie ye'),
                          ('區域','chiu yoq'),('疆域','cian yoq'),('聲域','sen yoq'),
                          ('忽','hueq'),('忽見','hueq cie'),('忽聞','hueq ven'),('疏忽','su hueq'),
                          ('寣','hueq'),('淴','hoq'),('淴浴','hoq yoq'),
                          ('防疫','baon yoq'),('差役','tsho yoq'),
                          ('喧囂','shioe shiau'),('俊俏','tsin tshiau'),('獸窟','seu khueq'),('拙見','tseq cie'),
                          ('月亮','gniuq lian'),('月亮','yuq lian'),('窘迫','ciun phaq'),
                          ('鬱江','iuq kaon'),('郁江','ioq kaon'),('差餉','tsho shian')]:
            if code not in actual[word]:
                raise ValueError(f'expected {word} {code}, got {actual[word]}')
        print(f'Rime verified {len(expected)} distinct dictionary headwords.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shared',type=Path,default=Path('/usr/share/rime-data'))
    check(parser.parse_args().shared.resolve())
