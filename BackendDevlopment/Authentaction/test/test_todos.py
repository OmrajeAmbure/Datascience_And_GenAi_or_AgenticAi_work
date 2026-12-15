from fastapi import status
from models import Todo
from .test_main import TestingSessionLocal, authenticated_client, client, test_todo

def test_read_all_authenticated(test_todo,authenticated_client):
    response = authenticated_client.get('/todos/')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{
        'id': 1,
        'title': 'Learn to code!',
        'description': "Need to learn everybody!",
        'priority': 5,
        'completed': False,
        'owner_id': 1,
    }]


def test_read_all_empty(authenticated_client):
    response = authenticated_client.get('/todos/')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == []

def test_read_one_authenticated(test_todo,authenticated_client):
    response = authenticated_client.get('/todos/1')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {
        'id': 1,
        'title': 'Learn to code!',
        'description': "Need to learn everybody!",
        'priority': 5,
        'completed': False,
        'owner_id': 1,
    }

def test_read_one_not_found(authenticated_client):
    response = authenticated_client.get('/todos/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Todo not found'}

def test_create_todo(test_todo,authenticated_client):
    todo_data = {
        'title': 'New Todo',
        'description': 'This is a new todo item.',
        'priority': 3,
        'completed': False,
    }
    response = authenticated_client.post('/todos/', json=todo_data)
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()['title'] == todo_data['title']
    assert response.json()['description'] == todo_data['description']
    assert response.json()['priority'] == todo_data['priority']
    assert response.json()['completed'] == todo_data['completed']
    assert response.json()['owner_id'] == 1
    assert response.json()['id'] is not None

def test_update_todo_authenticated(test_todo,authenticated_client):
    updated_data = {
        'title': 'Updated Todo',
        'description': 'This is an updated todo item.',
        'priority': 2,
        'completed': True,
    }
    response = authenticated_client.put('/todos/update_todo/1', json=updated_data)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['title'] == updated_data['title']
    assert response.json()['description'] == updated_data['description']
    assert response.json()['priority'] == updated_data['priority']
    assert response.json()['completed'] == updated_data['completed']
    assert response.json()['owner_id'] == 1

def test_update_todo_not_found(authenticated_client):
    updated_data = {
        'title': 'Updated Todo',
        'description': 'This is an updated todo item.',
        'priority': 2,
        'completed': True,
    }
    response = authenticated_client.put('/todos/update_todo/999', json=updated_data)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Todo not found'}

def test_delete_todo_authenticated(test_todo,authenticated_client):
    response = authenticated_client.delete('/todos/delete_todo/1')
    assert response.status_code == status.HTTP_200_OK
    # Verify that the todo is deleted
    response = authenticated_client.get('/todos/1')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    db = TestingSessionLocal()
    todo = db.query(Todo).filter(Todo.id == 1).first()
    assert todo is None
    db.close()

def test_delete_todo_not_found(authenticated_client):
    response = authenticated_client.delete('/todos/delete_todo/999')
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Todo not found'}