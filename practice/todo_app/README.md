# 할 일 관리 프로그램 v2

Python으로 만든 콘솔 할 일 관리 프로그램입니다.
Day 8의 함수 버전(v1)을 클래스·JSON·모듈 구조로 다시 만들었습니다.

## 기능
- 할 일 추가 / 완료 / 삭제 / 목록 보기
- 완료·미완료 필터, 제목 검색
- JSON 파일 저장 (껐다 켜도 유지)
- 잘못된 입력, 저장 파일 없음·손상·키 누락 처리

## 구조
| 파일 | 역할 |
|---|---|
| `models.py` | `Task`, `TodoList` 클래스 (데이터와 계산) |
| `storage.py` | JSON 저장·불러오기 |
| `main.py` | 메뉴와 입출력 |
| `test_models.py`, `test_storage.py` | pytest 테스트 18개 |

## 실행
```bash
python practice/todo_app/main.py
```

## 테스트
```bash
pytest practice/todo_app
```

## 만들면서 배운 것
- 클래스는 계산만, 메뉴 함수는 입출력만 맡도록 역할 나누기
- 저장 형식을 txt에서 JSON으로 바꿔 `|` 제목 버그 해결
- 모듈로 나눌 때 전역 변수 대신 매개변수와 return 사용
- 테스트는 통과뿐 아니라 일부러 실패시켜서 정말 잡아내는지 확인