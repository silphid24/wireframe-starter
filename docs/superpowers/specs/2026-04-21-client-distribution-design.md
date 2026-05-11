---
title: 고객사 배포용(`dist/`) 와이어프레임 폴더 생성
date: 2026-04-21
status: approved
---

## 목적

리빙라이프 고객사에 배포할 수 있도록, 개발 내부 파일을 제거하고 "개발 검토 단계" 표시를 추가한 순수 화면 HTML 파일 묶음을 배포용(`dist/`) 폴더에 생성한다.

## 결정 사항

| 항목 | 결정 |
|------|------|
| 위치 | `wireframe-starter/wireframe-starter/dist/` |
| 포함 서비스 | MES + MDM (SmartHACCP 제외) |
| 진입점 | 신규 통합 포털 `index.html` |
| 개발 내용 제거 | 프론트엔드 개발 가이드, API 엔드포인트, 변경 로그, 상태 태그, 버전 필터, 통계 카드 |
| 추가 요소 | 전 페이지 상단 "개발 검토 단계" 배너 |

## 폴더 구조

```
dist/
├── index.html                 ← 신규 통합 포털
├── mes/docs/wireframes/       ← MES HTML 복사 + 수정 (38개)
└── mdm/docs/wireframes/       ← MDM HTML 복사 + 수정 (19개)
```

## 각 HTML에서 제거할 요소

- `.dev-note` 전체 div (프론트엔드 개발 가이드, API 엔드포인트 테이블)
- `.changelog` 전체 div (변경 로그)
- `.stats` 전체 div (전체/기획확정/기획중 통계 카드)
- `.version-filter` 전체 div (버전 필터 버튼)
- `.tag.confirmed`, `.tag.wip`, `.tag.archive`, `.tag.new`, `.tag.enhance` 등 상태 태그
- `data-version` 관련 JS 필터 함수
- 관련 CSS 스타일 블록

## 각 HTML에 추가할 요소

모든 페이지 `<body>` 직후에 고정 배너 삽입:

```html
<div style="background:#fff8e1;border-bottom:2px solid #f9a825;padding:8px 20px;
  font-size:13px;font-weight:600;color:#795548;text-align:center;">
  ⚠ 개발 검토 단계 — 최종 확정 전 검토용 화면입니다
</div>
```

## 신규 포털 index.html

- 동일 스타일(Pretendard 폰트, 배경 #f5f5f5)
- 상단 "개발 검토 단계" 배너
- 클라이언트명: 리빙라이프
- 서비스 카드 2개: MES / MDM (각 화면 수 표시)
- 배포일 표시

## 구현 순서

1. `dist/` 폴더 생성
2. MES HTML 파일 전체 복사 → 각 파일 수정
3. MDM HTML 파일 전체 복사 → 각 파일 수정
4. 포털 `index.html` 신규 생성
