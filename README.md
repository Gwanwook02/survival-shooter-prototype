# Survival Shooter Prototype

대학교 2학년 2학기 Python 수업 기말과제로 제작한 2D 생존 슈팅 게임 프로토타입입니다. *Vampire Survivors*를 참고해 플레이어 이동, 적의 생성과 추적, 투사체, 충돌 판정 등 생존형 게임의 핵심 전투 시스템을 Python과 Pygame으로 구현했습니다.

## 제작 배경

완성된 상용 게임보다 하나의 전투 흐름을 구현하는 데 초점을 맞춘 학습용 과제입니다. 이동, 조준, 적 추적, 체력과 점수 표시가 게임 루프에서 어떻게 연결되는지 익히는 것이 목적이었습니다.

## 주요 기능

- WASD 이동과 화면 밖 이동 제한
- 일정한 간격으로 무작위 위치에 적 생성
- 벡터 계산을 이용한 적의 플레이어 추적
- 마우스 클릭 지점 방향으로 투사체 발사
- 투사체와 적의 충돌 판정 및 점수 증가
- 적과 플레이어가 충돌하면 체력 감소
- 체력과 점수 실시간 표시, 체력 소진 시 게임 오버, 10점 도달 시 클리어

## 조작 방법

| 입력 | 동작 |
| --- | --- |
| WASD | 이동 |
| 마우스 클릭 | 클릭 지점 방향으로 투사체 발사 |
| 창 닫기 | 게임 종료 |

## 실행 방법

Python 3 환경에서 저장소 폴더를 열고 실행합니다.

```bash
python -m pip install -r requirements.txt
python main.py
```

## AI 활용

개발 과정에서 AI를 함께 사용했습니다. 원본 주석에는 마우스 발사 이벤트를 포함한 게임 루프 일부를 **AI를 활용한 뒤 직접 수정한 코드**로 표시했습니다. 플레이어 이동, 적 생성 위치를 찾는 함수, 플레이어 피격 및 게임 종료 조건 구간 등은 원본 주석에서 AI가 작성하지 않은 부분으로 구분했습니다. 원본 코드와 주석은 그대로 보존했습니다.

## 향후 개선 방향

기본 전투 시스템을 바탕으로 비주얼, 타격감, UI를 보완해 처음 플레이하는 사람도 조작법과 목표를 쉽게 이해하고 전투 결과를 바로 알아볼 수 있는 게임으로 발전시키고자 합니다. 아래 항목은 아직 구현되지 않은 계획이며, 최종 목표는 누구나 내려받아 플레이하고 코드를 수정할 수 있는 **오픈소스 v1.0**을 공개하는 것입니다.

1. **비주얼 개선:** 플레이어, 적, 투사체를 색과 실루엣으로 구분하고, 적이 나타날 위치에 짧은 예고 효과를 추가합니다. 배경은 전투 요소가 묻히지 않도록 정리합니다.
2. **타격감 개선:** 적에게 명중했을 때 짧은 섬광과 효과음을 추가하고, 플레이어가 피해를 입었을 때는 다른 효과로 구분합니다. 효과가 겹쳐도 적과 투사체를 놓치지 않는지 확인합니다.
3. **UI와 플레이 흐름 개선:** 시작 화면에 조작법과 클리어 목표를 안내하고, 전투 중에는 체력과 목표까지 남은 점수를 쉽게 읽을 수 있게 합니다. 클리어·게임 오버 화면에서 결과를 보여주고 바로 재시작할 수 있도록 합니다.
4. **테스트와 난이도 조정:** Grok을 활용해 개선안을 비교하고, 명중 효과가 한 번만 재생되는지와 재시작 시 체력·점수가 초기화되는지 검증할 테스트를 마련할 계획입니다. 처음 플레이하는 사람이 별도 설명 없이 조작법을 익히고 명중과 피격을 구분할 수 있는지 확인하며, 플레이 결과를 바탕으로 적 등장 간격과 난이도를 조정합니다.
5. **오픈소스 v1.0 공개:** 실행 방법, 조작법, 변경 내역, 기여 방법을 문서로 정리합니다. 이미지와 음원의 재배포 조건을 확인하고, 코드의 사용·수정·재배포 조건을 명시하는 오픈소스 라이선스와 함께 GitHub에 v1.0을 릴리스할 계획입니다.

## Roadmap (English)

I want to build on the prototype’s core combat by improving the visuals, hit feedback, and UI. First-time players should be able to learn the controls, understand the objective, and see the result of each hit at a glance. The items below are planned, not implemented. The goal is an **open-source v1.0 release** that anyone can download, play, and modify.

1. **Visual clarity:** Use distinct colors and silhouettes for the player, enemies, and projectiles. Add a brief warning where an enemy is about to spawn, and keep the background from obscuring the action.
2. **Hit feedback:** Add a brief flash and sound when a shot hits an enemy, and use a distinct effect when the player takes damage. Check that enemies and projectiles stay easy to track when effects overlap.
3. **UI and game flow:** Show the controls and win condition on the start screen. Make health and the points still needed to win easy to read during combat. Show the result on the victory or game-over screen and let players restart immediately.
4. **Testing and difficulty tuning:** Use Grok to compare proposed changes and help write tests that verify hit effects trigger once per hit and that restarting resets health and score. Watch first-time players to see whether they can learn the controls without help and tell when they land a hit or take damage. Use playtest results to adjust enemy spawn intervals and difficulty.
5. **Open-source v1.0 release:** Document how to run and play the game, what changed, and how to contribute. Check redistribution rights for images and audio, then publish v1.0 on GitHub with an open-source license covering use, modification, and redistribution of the code.
