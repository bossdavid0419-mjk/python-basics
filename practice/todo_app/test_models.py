import pytest

from models import Task, TodoList, dict_to_task

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):      # 이 블록 안에서 ZeroDivisionError가 나야 통과
        10 / 0

def test_dict_to_task():
    data = {"title": "책|영화 정리", "done": True}
    task = dict_to_task(data)
    assert task.title == "책|영화 정리"
    assert task.done == True
    assert task.to_dict() == {"title": "책|영화 정리", "done": True}

def test_dict_to_task_missing_key():
    with pytest.raises(KeyError):
        dict_to_task({"title": "공부"})

def test_delete_invalid_number():
    todo_list = make_sample_list()
    with pytest.raises(IndexError):
        todo_list.delete(5)


def make_sample_list():
    todo_list = TodoList()
    todo_list.add("Python 공부")
    todo_list.add("운동하기")
    todo_list.add("C++ 공부")
    todo_list.complete(2)
    return todo_list

def test_new_task_is_not_done():
    task = Task("Python 공부")
    assert task.title == "Python 공부"
    assert task.done == False

def test_complete():
    task = Task("Python 공부")
    assert task.complete() == True
    assert task.done == True
    assert task.complete() == False

def test_str():
    task = Task("Python 공부")
    assert str(task) == "Python 공부 (미완료)"
    task.complete()
    assert str(task) == "Python 공부 (완료)"

def test_to_dict():
    task = Task("Python 공부")
    task.complete()
    assert task.to_dict() == {"title": "Python 공부", "done": True}

def test_add_and_count():
    todo_list = TodoList()
    assert todo_list.count_all() == 0           # 빈 목록으로 시작하는지

    todo_list.add("Python 공부")
    todo_list.add("운동하기")
    assert todo_list.count_all() == 2           # 추가한 만큼 늘어나는지 

def test_count_done_and_not_done():
    todo_list = make_sample_list()
    assert todo_list.count_done() == 1
    assert todo_list.count_not_done() == 2

def test_search():
    todo_list = make_sample_list()

    results = todo_list.search("공부")
    assert [task.title for task in results] == ["Python 공부", "C++ 공부"]
    assert todo_list.search("청소") == []

def test_is_valid_number():
    todo_list = make_sample_list()
    assert todo_list.is_valid_number(0) == False
    assert todo_list.is_valid_number(1) == True
    assert todo_list.is_valid_number(3) == True
    assert todo_list.is_valid_number(4) == False

def test_delete():
    todo_list = make_sample_list()
    
    removed = todo_list.delete(2)
    assert removed.title == "운동하기"
    assert todo_list.count_all() == 2
    assert todo_list.tasks[0].title == "Python 공부"
    assert todo_list.tasks[1].title == "C++ 공부"
