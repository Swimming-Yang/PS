# 백준 풀이 → 티스토리 글 초안

`백준/` 아래에 새 풀이가 올라오면 `.github/workflows/blog-draft.yml`이 돌면서

1. solved.ac에서 난이도·분류, 백준 문제 페이지에서 시간·메모리 제한을 가져오고
2. 문제 제목과 난이도가 들어간 카드 이미지를 그리고
3. Claude가 문제 요약, 제약 조건, 접근방법, 기억할 문법, AI 의견을 쓰고
4. 초안을 `blog-drafts` 브랜치(`drafts/`, `cards/`)에 저장한 뒤 `blog-draft` 라벨 이슈로 올립니다.

이슈의 마크다운 블록을 티스토리 마크다운 모드에 붙여 넣고 발행한 뒤 이슈를 닫으면 됩니다.

## 처음 한 번 설정

- 터미널에서 `claude setup-token` 실행 → 나온 토큰을 저장소 Settings > Secrets and variables > Actions에
  `CLAUDE_CODE_OAUTH_TOKEN`으로 추가 (Claude 구독 사용량에서 차감, 따로 API 키 불필요)
- 썸네일용 백준 로고를 `blog-drafts` 브랜치의 `assets/boj-logo.png`로 올려 두면 이슈마다 링크가 붙습니다.

## 직접 돌리기

Actions > 블로그 초안 만들기 > Run workflow에 문제 번호를 넣으면 그 문제 초안을 다시 만듭니다.

## solved.ac 인증 (필요할 때만)

solved.ac API는 2026년에 v3가 종료되고 v4로 바뀌었습니다. 지금은 익명 요청도 받지만 앞으로 막힐 수 있어서,
이슈에 "solved.ac 조회 실패(HTTP 401 ...)"가 보이면 backstage.solved.ac에서 앱을 등록하고
`SOLVED_AC_CLIENT_ID`, `SOLVED_AC_CLIENT_SECRET` 시크릿을 추가하세요.
