from models import TodoList
from storage import save_todos, load_todos


def test_save_and_load(tmp_path):
    path = tmp_path / "todos.json"             # 진짜 저장 파일 대신 임시 파일

    todo_list = TodoList()
    todo_list.add("Python 공부")
    todo_list.add("책|영화 정리")               # | 가 들어간 제목 (txt 방식에서 사라지던 것)
    todo_list.complete(2)
    save_todos(todo_list, path)                # 임시 파일에 저장

    loaded = load_todos(path)                  # 같은 파일에서 다시 불러오기
    assert loaded.count_all() == 2             # 개수가 그대로인지
    assert loaded.tasks[1].title == "책|영화 정리"   # | 제목이 깨지지 않았는지
    assert loaded.tasks[1].done == True        # 완료 상태까지 저장됐는지

def test_load_missing_file(tmp_path):
    path = tmp_path / "nonexistent.json"

    loaded = load_todos(path)

    assert loaded.count_all() == 0
    assert loaded.tasks == []

def test_load_broken_file(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("[ 이건 JSON이 아님", encoding="utf-8")

    loaded = load_todos(path)

    assert loaded.count_all() == 0
    assert loaded.tasks == []
    
def test_load_skips_missing_key(tmp_path):
    path = tmp_path / "missing_key.json"
    path.write_text(
        '[{"title": "정상", "done": false}, {"title": "키 빠짐"}]',
        encoding="utf-8",
    )

    loaded = load_todos(path)

    assert loaded.count_all() == 1
    assert loaded.tasks[0].title == "정상"
    assert loaded.tasks[0].done is False

def test_load_empty_list(tmp_path):
    path = tmp_path / "empty.json"
    path.write_text("[]", encoding="utf-8")

    loaded = load_todos(path)

    assert loaded.count_all() == 0
    assert loaded.tasks == []