# openhands-demo

OpenHands 에이전트의 이슈 → 브랜치 → 코딩 → 테스트 → PR 워크플로우 데모입니다.

## TODO CLI

Python 표준 라이브러리만 사용하는 간단한 할 일 관리 CLI입니다.

```bash
python todo.py add "우유 사기"     # 할 일 추가
python todo.py list               # 목록 보기
python todo.py done 1             # 1번 완료 처리
python todo.py remove 1           # 1번 삭제
python todo.py --file my.json list  # 저장 파일 지정 (기본: todos.json)
```

데이터는 JSON 파일(`todos.json`)에 저장됩니다.

## 슬링샷 게임 → 독립 저장소로 이전됨

`project-1/`에서 개발되던 앵그리버드 스타일 슬링샷 게임은
**[ramius-deepseek/slingshot-game](https://github.com/ramius-deepseek/slingshot-game)**
저장소로 이전되었습니다. 게임 관련 새 작업은 그 저장소에서 진행합니다.

## 테스트

```bash
python -m unittest -v    # TODO CLI 테스트 22개
```
