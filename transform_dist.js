// dist 폴더용 와이어프레임 변환 스크립트 (Node.js)
const fs = require('fs');
const path = require('path');

const BASE_DIR = __dirname;
const DIST_MES = path.join(BASE_DIR, 'dist', 'mes', 'docs', 'wireframes');
const DIST_MDM = path.join(BASE_DIR, 'dist', 'mdm', 'docs', 'wireframes');

const BANNER =
  '<div style="background:#fff8e1;border-bottom:2px solid #f9a825;' +
  'padding:10px 20px;font-size:13px;font-weight:600;color:#795548;' +
  'text-align:center;position:sticky;top:0;z-index:999;">\n' +
  '  &#9888;&nbsp; 개발 검토 단계 &mdash; 최종 확정 전 검토용 화면입니다\n' +
  '</div>';

// 클래스명으로 div 블록 제거 (중첩 div 깊이 카운터 방식)
function removeDivBlock(html, className) {
  const re = new RegExp(
    '[ \\t]*<div[^>]*\\bclass="[^"]*\\b' + className.replace(/-/g, '\\-') + '\\b[^"]*"[^>]*>',
    'g'
  );
  let result = html;
  let match;
  while ((match = re.exec(result)) !== null) {
    const start = match.index;
    let pos = match.index + match[0].length;
    let depth = 1;
    let end = pos;
    while (depth > 0 && pos < result.length) {
      const o = result.indexOf('<div', pos);
      const c = result.indexOf('</div>', pos);
      if (c === -1) break;
      if (o !== -1 && o < c) {
        depth++;
        pos = o + 4;
      } else {
        depth--;
        pos = c + 6;
        if (depth === 0) end = pos;
      }
    }
    const before = result.slice(0, start).replace(/\n+$/, '');
    const after = result.slice(end).replace(/^\n+/, '');
    result = before + '\n' + after;
    re.lastIndex = 0; // reset after mutation
  }
  return result;
}

// 카드 상태 태그 배지 제거
function removeTagSpans(html) {
  return html.replace(/[ \t]*<span class="tag[^"]*">[\s\S]*?<\/span>/g, '');
}

// data-version="archive" 카드 제거
function removeArchiveCards(html) {
  return html.replace(/[ \t]*<a[^>]*data-version="archive"[^>]*>[\s\S]*?<\/a>\s*/g, '');
}

// JS 함수 선언 제거
function removeJsFunction(html, funcName) {
  const re = new RegExp('\\s*function\\s+' + funcName + '\\s*\\([^)]*\\)\\s*\\{', 'g');
  let result = html;
  let match;
  while ((match = re.exec(result)) !== null) {
    const start = match.index;
    let pos = match.index + match[0].length;
    let depth = 1;
    let end = pos;
    while (depth > 0 && pos < result.length) {
      const o = result.indexOf('{', pos);
      const c = result.indexOf('}', pos);
      if (c === -1) break;
      if (o !== -1 && o < c) {
        depth++;
        pos = o + 1;
      } else {
        depth--;
        pos = c + 1;
        if (depth === 0) end = pos;
      }
    }
    result = result.slice(0, start) + result.slice(end);
    re.lastIndex = 0;
  }
  return result;
}

// CSS 단일 라인 규칙 제거 (selector { ... })
function removeCssRules(html, selectors) {
  let result = html;
  for (const sel of selectors) {
    const escaped = sel.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    // 한 줄 CSS 규칙 매칭: \n  .selector { ... }
    const re = new RegExp('\n[ \\t]*' + escaped + '[ \\t]*\\{[^}]*\\}', 'g');
    result = result.replace(re, '');
  }
  return result;
}

// <body> 직후 배너 삽입
function addBanner(html) {
  return html.replace(/(<body[^>]*>)/, '$1\n' + BANNER);
}

// 개별 파일 제거 대상 CSS (dev-note, api-table 관련)
const CSS_INDIVIDUAL = [
  '.dev-note', '.dev-note-header', '.dev-note-body',
  '.dev-note-section', '.dev-note-section:nth-child(odd)', '.dev-note-section.full',
  '.dev-note-section h5', '.dev-note-section p',
  '.api-table', '.api-table th', '.api-table td', '.api-table code',
  '.api-table .method', '.api-table .get', '.api-table .post',
  '.api-table .patch', '.api-table .put', '.api-table .delete',
  '.dev-note-section .rule', '.dev-note-section .rule .dot',
];

// 인덱스 파일 제거 대상 CSS (stats, changelog, version-filter, log, tag badge)
const CSS_INDEX = [
  '.stats', '.stat', '.stat .s-value', '.stat .s-label',
  '.version-filter', '.version-filter-label',
  '.filter-btn', '.filter-btn:hover', '.filter-btn.active', '.filter-btn .filter-count',
  '.changelog', '.changelog-header', '.changelog-header h3', '.changelog-header .toggle-btn',
  '.changelog-body', '.changelog-body.collapsed',
  '.log-item', '.log-date', '.log-screen', '.log-screen .log-ver',
  '.log-desc', '.log-tag', '.log-tag.add', '.log-tag.update', '.log-tag.new',
  '.tag.confirmed', '.tag.wip', '.tag.archive',
];

// 개별 화면 파일 처리
function processIndividual(fpath) {
  let html = fs.readFileSync(fpath, 'utf8');
  html = removeDivBlock(html, 'dev-note');
  html = removeCssRules(html, CSS_INDIVIDUAL);
  fs.writeFileSync(fpath, html, 'utf8');
  console.log('  [개별] ' + path.basename(fpath));
}

// 서비스 인덱스 파일 처리
function processIndex(fpath) {
  let html = fs.readFileSync(fpath, 'utf8');
  html = removeDivBlock(html, 'stats');
  html = removeDivBlock(html, 'version-filter');
  html = removeDivBlock(html, 'changelog');
  html = removeArchiveCards(html);
  html = removeTagSpans(html);
  html = removeJsFunction(html, 'filterVersion');
  html = removeJsFunction(html, 'toggleChangelog');
  html = html.replace(/\s*onclick="filterVersion\([^)]*\)"/g, '');
  html = html.replace(/\s*data-version="[^"]*"/g, '');
  html = removeCssRules(html, [...CSS_INDIVIDUAL, ...CSS_INDEX]);
  fs.writeFileSync(fpath, html, 'utf8');
  console.log('  [인덱스] ' + path.basename(fpath));
}

function processDir(dirpath) {
  const files = fs.readdirSync(dirpath).filter(f => f.endsWith('.html')).sort();
  for (const fname of files) {
    const fpath = path.join(dirpath, fname);
    if (fname === 'index.html') {
      processIndex(fpath);
    } else {
      processIndividual(fpath);
    }
  }
}

console.log('=== MES 처리 중...');
processDir(DIST_MES);
console.log('=== MDM 처리 중...');
processDir(DIST_MDM);
console.log('=== 완료!');
