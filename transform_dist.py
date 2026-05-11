#!/usr/bin/env python3
"""dist 폴더용 와이어프레임 변환 스크립트"""
import os, re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIST_MES = os.path.join(BASE_DIR, 'dist', 'mes', 'docs', 'wireframes')
DIST_MDM = os.path.join(BASE_DIR, 'dist', 'mdm', 'docs', 'wireframes')

BANNER = (
    '<div style="background:#fff8e1;border-bottom:2px solid #f9a825;'
    'padding:10px 20px;font-size:13px;font-weight:600;color:#795548;'
    'text-align:center;position:sticky;top:0;z-index:999;">\n'
    '  &#9888;&nbsp; 개발 검토 단계 &mdash; 최종 확정 전 검토용 화면입니다\n'
    '</div>'
)


def remove_div_block(html, class_name):
    """클래스명으로 div 블록 제거 (중첩 div 정확 처리)"""
    pattern = re.compile(
        r'[ \t]*<div[^>]*\bclass="[^"]*\b' + re.escape(class_name) + r'\b[^"]*"[^>]*>',
        re.DOTALL
    )
    result = html
    while True:
        match = pattern.search(result)
        if not match:
            break
        start = match.start()
        pos = match.end()
        depth = 1
        end = pos
        while depth > 0 and pos < len(result):
            o = result.find('<div', pos)
            c = result.find('</div>', pos)
            if c == -1:
                break
            if o != -1 and o < c:
                depth += 1
                pos = o + 4
            else:
                depth -= 1
                pos = c + 6
                if depth == 0:
                    end = pos
        result = result[:start].rstrip('\n') + '\n' + result[end:].lstrip('\n')
    return result


def remove_tag_spans(html):
    """카드의 상태 태그 배지 제거"""
    return re.sub(r'[ \t]*<span class="tag[^"]*">.*?</span>', '', html, flags=re.DOTALL)


def remove_archive_cards(html):
    """data-version=archive 카드 전체 제거"""
    return re.sub(
        r'[ \t]*<a[^>]*data-version="archive"[^>]*>.*?</a>\s*',
        '', html, flags=re.DOTALL
    )


def remove_js_function(html, func_name):
    """JS 함수 선언 제거"""
    pattern = re.compile(
        r'\s*function\s+' + re.escape(func_name) + r'\s*\([^)]*\)\s*\{',
        re.DOTALL
    )
    result = html
    while True:
        match = pattern.search(result)
        if not match:
            break
        start = match.start()
        pos = match.end()
        depth = 1
        end = pos
        while depth > 0 and pos < len(result):
            o = result.find('{', pos)
            c = result.find('}', pos)
            if c == -1:
                break
            if o != -1 and o < c:
                depth += 1
                pos = o + 1
            else:
                depth -= 1
                pos = c + 1
                if depth == 0:
                    end = pos
        result = result[:start] + result[end:]
    return result


def add_banner(html):
    """<body> 직후 배너 삽입"""
    return re.sub(r'(<body[^>]*>)', r'\1\n' + BANNER, html, count=1)


def process_individual(fpath):
    """개별 화면 파일 처리 — dev-note 제거"""
    with open(fpath, encoding='utf-8') as f:
        html = f.read()
    html = remove_div_block(html, 'dev-note')
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'  [개별] {os.path.basename(fpath)}')


def process_index(fpath):
    """서비스 인덱스 파일 처리 — 개발 전용 섹션 전부 제거"""
    with open(fpath, encoding='utf-8') as f:
        html = f.read()
    # 섹션 블록 제거
    html = remove_div_block(html, 'stats')
    html = remove_div_block(html, 'version-filter')
    html = remove_div_block(html, 'changelog')
    # 아카이브 카드 제거
    html = remove_archive_cards(html)
    # 상태 태그 배지 제거
    html = remove_tag_spans(html)
    # JS 함수 제거
    html = remove_js_function(html, 'filterVersion')
    html = remove_js_function(html, 'toggleChangelog')
    # 속성 정리
    html = re.sub(r'\s*onclick="filterVersion\([^)]*\)"', '', html)
    html = re.sub(r'\s*data-version="[^"]*"', '', html)
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'  [인덱스] {os.path.basename(fpath)}')


def process_dir(dirpath):
    for fname in sorted(os.listdir(dirpath)):
        if not fname.endswith('.html'):
            continue
        fpath = os.path.join(dirpath, fname)
        if fname == 'index.html':
            process_index(fpath)
        else:
            process_individual(fpath)


if __name__ == '__main__':
    print('=== MES 처리 중...')
    process_dir(DIST_MES)
    print('=== MDM 처리 중...')
    process_dir(DIST_MDM)
    print('=== 완료!')
