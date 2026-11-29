#!/usr/bin/env python3
"""
Slide Loop v3 程式檢查（S4）

用法：
  python skills/slide-loop/checks/check_slides.py output/slides.html \
    --wiki-root . --brand config/brand.yaml \
    --out output/reports/round-N-check.json --shots output/reports/round-N-shots

需要：pip install playwright pyyaml pillow && playwright install chromium
"""
import argparse, json, re, sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("缺少 pyyaml：pip install pyyaml")
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("缺少 playwright：pip install playwright && playwright install chromium")
try:
    from PIL import Image
except ImportError:
    Image = None

SLIDE_W, SLIDE_H = 1280, 720
PX_PER_PT = 1280 / (13.333 * 72)          # 1280px = 13.333in
NUM_RE = re.compile(r'(?<![\d.])\d+(?:\.\d+)?(?![\d.])')
HEX_RE = re.compile(r'#[0-9A-Fa-f]{6}\b')
NO_NUM_OK = re.compile(r'^\s*(?:0?\d{1,2}|第\s*\d{1,2}\s*[頁步章節]|步驟\s*\d{1,2}|Step\s*\d{1,2})\s*$', re.I)
EXCLUDED_RULE = re.compile(r'^\s*-\s*\[(?:淘汰|觀察)')


def load_brand(path):
    b = yaml.safe_load(Path(path).read_text(encoding='utf-8'))
    palette = {v['hex'].upper() for v in b.get('colors', {}).values()
               if isinstance(v, dict) and str(v.get('hex', '')).startswith('#')}
    palette.add('#FFFFFF')
    sp = b.get('spacing_pt', {})
    margin_pt = sp.get('page_margin', 48)
    ts = b.get('type_scale_pt', {})
    body_min = ts.get('body', {}).get('min', 24)
    caption = ts.get('caption', {}).get('size', 16)
    radius_pt = b.get('shapes', {}).get('corner_radius_pt', 8)
    accent = [b['colors'][k]['hex'].upper() for k in ('accent', 'accent_text') if k in b.get('colors', {})]
    area_max = str(b.get('allocation_limits', {}).get('accent_area_max', '10%')).rstrip('%')
    return dict(palette=palette, margin_px=margin_pt * PX_PER_PT,
                body_min_px=body_min * PX_PER_PT, caption_px=caption * PX_PER_PT,
                radius_px=radius_pt * PX_PER_PT if isinstance(radius_pt, (int, float)) else None,
                accent=accent, area_max=float(area_max) / 100)


def frontmatter(text):
    m = re.match(r'^---\n(.*?)\n---', text, re.S)
    if not m:
        return {}
    try:
        return yaml.safe_load(m.group(1)) or {}
    except Exception:
        return {}


def display_name(rel, text):
    """出處要顯示的頁面名稱：wiki 頁取 H1 括號前文字；brand.yaml 為「品牌規範」"""
    if rel.endswith('brand.yaml'):
        return '品牌規範'
    m = re.search(r'^#\s+(.+)$', text or '', re.M)
    if not m:
        return Path(rel).stem
    return re.split(r'[（(]', m.group(1))[0].strip()


def usable_text(text):
    """去掉淘汰、觀察規則與刪除線後的文字，作為數字比對的依據"""
    keep = []
    for line in text.splitlines():
        if EXCLUDED_RULE.match(line) or '~~' in line:
            continue
        keep.append(line)
    return '\n'.join(keep)


def hex_of(rgb):
    m = re.match(r'rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)', rgb or '')
    if not m:
        return None, 0
    a = float(m.group(4)) if m.group(4) is not None else 1.0
    return '#%02X%02X%02X' % tuple(int(m.group(i)) for i in (1, 2, 3)), a


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


JS_COLLECT = r"""
() => {
  const out = [];
  const slides = [...document.querySelectorAll('section.slide')];
  const effBg = (el) => {
    while (el && el.nodeType === 1) {
      const c = getComputedStyle(el).backgroundColor;
      if (c && !/rgba\(0, 0, 0, 0\)|transparent/.test(c)) return c;
      el = el.parentElement;
    }
    return 'rgb(255, 255, 255)';
  };
  slides.forEach((s, i) => {
    const sr = s.getBoundingClientRect();
    const info = {
      index: i + 1,
      kind: s.dataset.kind || 'content',
      sources: (s.dataset.sources || '').split(',').map(x => x.trim()).filter(Boolean),
      sourceText: [...s.querySelectorAll('.source')].map(e => e.innerText).join(' '),
      sourceVisible: [...s.querySelectorAll('.source')].some(e => {
        const r = e.getBoundingClientRect(); const st = getComputedStyle(e);
        return r.width > 0 && r.height > 0 && st.visibility !== 'hidden' && st.display !== 'none' && parseFloat(st.opacity) > 0;
      }),
      rect: {x: sr.x, y: sr.y, w: sr.width, h: sr.height},
      checkText: '', noNum: [], texts: [], elements: [], overflow: s.scrollWidth > s.clientWidth + 1 || s.scrollHeight > s.clientHeight + 1,
      hasRawImg: [...s.querySelectorAll('img')].some(im => /raw\//.test(im.getAttribute('src') || '')),
      hasSource: s.querySelectorAll('.source').length > 0,
      hasPageNo: s.querySelectorAll('.page-no').length > 0,
      wrongDemos: [...s.querySelectorAll('.demo-wrong')].map(d => { const r = d.getBoundingClientRect(); return {x: r.x - sr.x, y: r.y - sr.y, w: r.width, h: r.height}; }),
      wrongLabels: [...s.querySelectorAll('.wrong-label')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; }).map(e => e.innerText.trim()),
    };
    const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
    let n; const parts = [];
    while ((n = walker.nextNode())) {
      const t = n.textContent; if (!t.trim()) continue;
      const p = n.parentElement;
      const range = document.createRange(); range.selectNodeContents(n);
      const r = range.getBoundingClientRect();
      const st = getComputedStyle(p);
      const inDemo = !!p.closest('.demo'), inNoNum = !!p.closest('.no-num');
      const meta = !!p.closest('.source, .page-no');
      const wrong = !!p.closest('.demo-wrong');
      if (!inDemo && !inNoNum && !meta) parts.push(t);
      info.texts.push({text: t.trim().slice(0, 40), fontPx: parseFloat(st.fontSize), color: st.color, bg: effBg(p),
        bold: parseInt(st.fontWeight) >= 600, meta, demo: inDemo, wrong,
        rect: {x: r.x - sr.x, y: r.y - sr.y, w: r.width, h: r.height}});
    }
    s.querySelectorAll('.no-num').forEach(e => info.noNum.push(e.innerText));
    info.checkText = parts.join(' ');
    [s, ...s.querySelectorAll('*')].forEach(e => {
      const st = getComputedStyle(e);
      const r = e.getBoundingClientRect();
      const rad = [st.borderTopLeftRadius, st.borderTopRightRadius, st.borderBottomRightRadius, st.borderBottomLeftRadius].map(parseFloat);
      const isSvg = e instanceof SVGElement;
      info.elements.push({
        tag: e.tagName.toLowerCase(), cls: (e.getAttribute('class') || '').slice(0, 40),
        color: st.color, bg: st.backgroundColor, bgImage: st.backgroundImage,
        borders: ['Top','Right','Bottom','Left'].map(k => ({w: parseFloat(st['border'+k+'Width']), c: st['border'+k+'Color']})),
        shadow: st.boxShadow, textShadow: st.textShadow, filter: st.filter,
        fill: isSvg ? st.fill : null, stroke: isSvg ? st.stroke : null,
        radius: rad, w: r.width, h: r.height, wrong: !!e.closest('.demo-wrong'),
      });
    });
    out.push(info);
  });
  return out;
}
"""

JS_FONT = r"""
(fams) => {
  const probe = '測試中文字體寬度ABCabc123';
  const w = (ff) => { const s = document.createElement('span'); s.style.cssText = 'position:absolute;font-size:40px;white-space:nowrap;font-family:' + ff; s.textContent = probe; document.body.appendChild(s); const v = s.getBoundingClientRect().width; s.remove(); return v; };
  const res = {};
  for (const f of fams) res[f] = Math.abs(w('"' + f + '", monospace') - w('monospace')) > 0.5 || Math.abs(w('"' + f + '", serif') - w('serif')) > 0.5;
  return res;
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('html')
    ap.add_argument('--wiki-root', default='.')
    ap.add_argument('--brand', default='config/brand.yaml')
    ap.add_argument('--out', required=True)
    ap.add_argument('--shots', default=None, help='每頁截圖輸出資料夾（給 S5b 視覺審查用）')
    a = ap.parse_args()

    root = Path(a.wiki_root).resolve()
    brand = load_brand(a.brand)
    html = Path(a.html).resolve()
    shots = Path(a.shots) if a.shots else Path(a.out).with_suffix('').parent / (Path(a.out).stem.replace('-check', '') + '-shots')
    shots.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': SLIDE_W, 'height': SLIDE_H}, device_scale_factor=1)
        pg.goto(html.as_uri() + '?check=1')
        pg.wait_for_timeout(300)
        slides = pg.evaluate(JS_COLLECT)
        fonts = pg.evaluate(JS_FONT, ['Noto Sans TC', 'Noto Sans CJK TC'])
        shot_files = []
        for i, el in enumerate(pg.query_selector_all('section.slide'), 1):
            f = shots / f'slide-{i:02d}.png'
            el.screenshot(path=str(f))
            shot_files.append(str(f))
        b.close()

    checks = {}
    def add(cid, name, page, detail, level='blocking'):
        checks.setdefault(cid, {'id': cid, 'name': name, 'issues': []})
        checks[cid]['issues'].append({'page': page, 'level': level, 'detail': detail})
    names = {
        'C1': '每頁都有出處', 'C2': '引用頁存在且可信', 'C3': '數字與色碼有依據',
        'C4': 'no-num 格式', 'C5': '總頁數 8–15', 'C6': '溢出與邊距',
        'C7': '字級下限', 'C8': '只用品牌色', 'C9': '文字對比', 'C10': '禁止效果（陰影、漸層、濾鏡）',
        'C11': '圓角一致', 'C12': '強調色面積', 'C13': '不使用 raw/ 截圖',
        'C14': '錯誤示意圖有標示', 'C15': '品牌字型已安裝',
    }

    src_cache = {}
    def source_text(rel):
        if rel in src_cache:
            return src_cache[rel]
        f = root / rel
        txt = f.read_text(encoding='utf-8') if f.exists() else None
        src_cache[rel] = txt
        return txt

    if not any(fonts.values()):
        add('C15', names['C15'], None, '找不到 Noto Sans TC（思源黑體），截圖與字寬檢查不可信；請先安裝字型')

    if not 8 <= len(slides) <= 15:
        add('C5', names['C5'], None, f'目前 {len(slides)} 頁')

    m = brand['margin_px']
    for s in slides:
        pno = s['index']
        # C1
        if not s['sources']:
            add('C1', names['C1'], pno, 'data-sources 是空的')
        if s['kind'] in ('cover', 'chapter'):
            if s['hasSource'] or s['hasPageNo']:
                add('C1', names['C1'], pno, '封面、章節頁不放 .source 與 .page-no')
        else:
            if not s['sourceVisible']:
                add('C1', names['C1'], pno, '沒有可見的 .source')
            for src in s['sources']:
                nm = display_name(src, source_text(src))
                if nm not in s['sourceText']:
                    add('C1', names['C1'], pno, f'.source 要顯示頁面名稱「{nm}」（對應 {src}）')
                if 'wiki/' in s['sourceText'] or '.md' in s['sourceText'] or '.yaml' in s['sourceText']:
                    add('C1', names['C1'], pno, '.source 只顯示頁面名稱，不顯示檔案路徑')
                    break
        # C2
        corpus = []
        for src in s['sources']:
            txt = source_text(src)
            if txt is None:
                add('C2', names['C2'], pno, f'找不到 {src}')
                continue
            if src.startswith('wiki/') and src.endswith('.md'):
                fm = frontmatter(txt)
                if fm.get('maturity') != 'usable':
                    add('C2', names['C2'], pno, f'{src} 的 maturity 是 {fm.get("maturity")}，只能引用 usable 頁')
                if fm.get('type') == 'source':
                    add('C2', names['C2'], pno, f'{src} 是 sources 摘要頁；請引用 layouts／principles／components', 'advisory')
            corpus.append(usable_text(txt))
        corpus = '\n'.join(corpus)
        # C3
        if corpus:
            for num in set(NUM_RE.findall(s['checkText'])):
                if not re.search(r'(?<![\d.])' + re.escape(num) + r'(?![\d.])', corpus):
                    add('C3', names['C3'], pno, f'數字「{num}」在引用頁（排除淘汰與觀察規則）找不到')
            for hx in set(h.upper() for h in HEX_RE.findall(s['checkText'])):
                if hx.lower() not in corpus.lower():
                    add('C3', names['C3'], pno, f'色碼 {hx} 在引用頁找不到')
        # C4
        for t in s['noNum']:
            if not NO_NUM_OK.match(t):
                add('C4', names['C4'], pno, f'no-num 內容「{t.strip()[:20]}」不是純序號')
        # C6
        if s['overflow']:
            add('C6', names['C6'], pno, '內容超出 1280×720')
        for t in s['texts']:
            r = t['rect']
            if r['w'] == 0:
                continue
            tol = max(1, 0.2 * t['fontPx'])   # 中文字型的字框含上下留白，垂直方向給字級 20% 的容差
            if r['x'] < m - 1 or r['y'] < m - tol or r['x'] + r['w'] > SLIDE_W - m + 1 or r['y'] + r['h'] > SLIDE_H - m + tol:
                add('C6', names['C6'], pno, f'文字「{t["text"]}」超出 page_margin（{m:.0f}px）')
        # C7, C9
        for t in s['texts']:
            if t['wrong']:
                continue
            minpx = brand['caption_px'] if t['meta'] else brand['body_min_px']
            if t['fontPx'] + 0.5 < minpx:
                add('C7', names['C7'], pno, f'「{t["text"]}」{t["fontPx"]:.0f}px，低於 {minpx:.0f}px')
            fg, fa = hex_of(t['color']); bg, _ = hex_of(t['bg'])
            if fg and bg and fa > 0:
                need = 3.0 if t['fontPx'] >= brand['body_min_px'] - 0.5 else 4.5
                cr = contrast(fg, bg)
                if cr < need:
                    add('C9', names['C9'], pno, f'「{t["text"]}」{fg} on {bg} 對比 {cr:.2f}，需要 ≥ {need}')
        # C8, C10, C11
        bad_colors, radii = set(), set()
        for e in s['elements']:
            if e['wrong']:
                continue
            cands = [e['color'], e['bg'], e['fill'], e['stroke']] + [bd['c'] for bd in e['borders'] if bd['w'] > 0]
            for c in cands:
                if not c or c == 'none':
                    continue
                h, al = hex_of(c)
                if h and al > 0 and h not in brand['palette']:
                    bad_colors.add(h)
            if e['shadow'] not in (None, 'none') or e['textShadow'] not in (None, 'none'):
                add('C10', names['C10'], pno, f'{e["tag"]}.{e["cls"]} 有陰影')
            if e['bgImage'] and 'gradient' in e['bgImage']:
                add('C10', names['C10'], pno, f'{e["tag"]}.{e["cls"]} 有漸層')
            if e['filter'] not in (None, 'none'):
                add('C10', names['C10'], pno, f'{e["tag"]}.{e["cls"]} 有 filter 效果')
            for rv in e['radius']:
                if rv > 0.5:
                    is_circle = abs(e['w'] - e['h']) < 2 and rv >= min(e['w'], e['h']) / 2 - 1
                    if not is_circle:
                        radii.add(round(rv, 1))
        for h in sorted(bad_colors):
            add('C8', names['C8'], pno, f'使用了 brand.yaml 以外的顏色 {h}')
        if brand['radius_px']:
            for rv in sorted(radii):
                if abs(rv - brand['radius_px']) > 1:
                    add('C11', names['C11'], pno, f'圓角 {rv}px，品牌規定 {brand["radius_px"]:.1f}px（或 0）')
        # C14
        if s['wrongDemos'] and not any(('錯誤' in t) or ('改前' in t) for t in s['wrongLabels']):
            add('C14', names['C14'], pno, '有 .demo-wrong，但頁面上沒有可見的 .wrong-label（文字需含「錯誤」或「改前」）')
        # C13
        if s['hasRawImg']:
            add('C13', names['C13'], pno, '直接使用 raw/ 的圖片；範例請用 HTML／CSS／SVG 重畫')

    # C12 強調色面積
    if Image is None:
        add('C12', names['C12'], None, '未安裝 pillow，略過強調色面積檢查', 'advisory')
    else:
        acc = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in brand['accent']]
        for s, f in zip(slides, shot_files):
            if s['kind'] == 'cover':
                continue
            im = Image.open(f).convert('RGB').resize((320, 180))
            px = list(im.get_flattened_data()) if hasattr(im, 'get_flattened_data') else list(im.getdata())
            k = 320 / SLIDE_W
            masks = [(r['x'] * k, r['y'] * k, (r['x'] + r['w']) * k, (r['y'] + r['h']) * k) for r in s['wrongDemos']]
            def masked(idx):
                x, y = idx % 320, idx // 320
                return any(m0 <= x <= m2 and m1 <= y <= m3 for m0, m1, m2, m3 in masks)
            cnt = [i for i in range(len(px)) if not masked(i)]
            hit = sum(1 for i in cnt if any(sum(abs(px[i][c] - a[c]) for c in range(3)) < 40 for a in acc))
            ratio = hit / max(1, len(cnt))
            if ratio > brand['area_max']:
                add('C12', names['C12'], s['index'], f'強調色約佔 {ratio:.0%}，上限 {brand["area_max"]:.0%}')

    result = []
    for cid in names:
        c = checks.get(cid, {'id': cid, 'name': names[cid], 'issues': []})
        blocking = [x for x in c['issues'] if x['level'] == 'blocking']
        c['status'] = 'FAIL' if blocking else 'PASS'
        result.append(c)
    report = {
        'pages': len(slides),
        'pass': all(c['status'] == 'PASS' for c in result),
        'blocking_count': sum(1 for c in result for x in c['issues'] if x['level'] == 'blocking'),
        'screenshots': shot_files,
        'fonts': fonts,
        'checks': result,
    }
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    for c in result:
        print(f"{c['id']:>4} {c['status']}  {c['name']}  ({len(c['issues'])} 項)")
    print('RESULT', 'PASS' if report['pass'] else 'FAIL', f"blocking={report['blocking_count']}")
    sys.exit(0 if report['pass'] else 1)


if __name__ == '__main__':
    main()
