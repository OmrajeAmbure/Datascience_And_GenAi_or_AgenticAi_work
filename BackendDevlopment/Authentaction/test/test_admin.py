from fastapi import status

from models import Todo
from .test_main import TestingSessionLocal, authenticated_client, client, test_todo


# @pytest.fixture
# def test_todo():
#     db = TestingSessionLocal()
#     db.query(Todo).delete()
#     todo = Todo(
#         title='Learn to code!',
#         description='Need to learn everybody!',
#         priority=5,
#         completed=False,
#         owner_id=1,
#     )
#     db.add(todo)
#     db.commit()
#     try:
#         yield todo
#     finally:
#         db.query(Todo).delete()
#         db.commit()
#         db.close()


def test_admin_read_all_authenticated(test_todo,authenticated_client):
    response = authenticated_client.get('/admin/todo')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{
        'id': 1,
        'title': 'Learn to code!',
        'description': "Need to learn everybody!",
        'priority': 5,
        'completed': False,
        'owner_id': 1,
    }]

def test_admin_read_all_empty(authenticated_client):
    response = authenticated_client.get('/admin/todo')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == []
    # Verify that the response is an empty list

def test_admin_delete_todo_authenticated(test_todo,authenticated_client):
    response = authenticated_client.delete('/admin/delete_todo/1')
    assert response.status_code == status.HTTP_204_NO_CONTENT
    # Verify that the todo is deleted
    db = TestingSessionLocal()
    todo = db.query(Todo).filter(Todo.id == 1).first()
    assert todo is None
    db.close()

def test_admin_delete_todo_not_found(authenticated_client):
    response = authenticated_client.delete('/admin/delete_todo/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "Todo not found"}