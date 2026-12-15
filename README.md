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

## project-1: 슬링샷 버드 (앵그리버드 스타일 게임)

직접 구현한 2D 물리 엔진 기반의 슬링샷 게임입니다. 새총을 드래그해 새를 발사하고,
나무·돌·유리 구조물을 부수고 돼지를 처치하세요.

```bash
pip install pygame        # 또는 pygame-ce (Python 3.14+ 권장)
python project-1/main.py
```

- **조작**: 새를 드래그 → 놓으면 발사 (궤적 미리보기 표시)
- **키**: `R` 재시작, `N` 다음 레벨, `1`~`3` 레벨 선택, `ESC` 종료
- **레벨**: 유리 탑 → 나무 쌍둥이 탑 → 돌 요새 (난이도 상승)
- **점수**: 블록 파괴 + 돼지 처치 + 남은 새 보너스, 별 1~3개 평가
- **구조**: 물리/레벨/게임 로직은 표준 라이브러리만 사용 (헤드리스 테스트 가능),
  렌더링만 pygame 사용

| 파일 | 역할 |
|------|------|
| `project-1/physics.py` | 중력·충돌·임펄스·데미지 물리 엔진 |
| `project-1/levels.py` | 레벨 3종 정의, 별 점수 기준 |
| `project-1/game.py` | 조준·발사·턴·승패 상태 머신 |
| `project-1/main.py` | pygame 렌더링과 입력 루프 |

## 테스트

```bash
python -m unittest -v                          # TODO CLI (22개)
cd project-1
python -m unittest discover -s tests -v        # 슬링샷 게임 (25개)
```
