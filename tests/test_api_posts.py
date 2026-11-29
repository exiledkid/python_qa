from api.post import PostModel
from faker import Faker
import pytest

@pytest.mark.parametrize('post_id', [1, 7, 15, 100])
def test_get_post_contract(post_api_client, post_id):
    response = post_api_client.get_post_by_id(post_id)

    assert response.status_code == 200

    response_json = response.json()
    validated_response = PostModel(**response_json)

    assert validated_response.id == post_id


def test_create_post(post_api_client, faker: Faker):
    title = faker.word()
    body = faker.sentence()
    userId = 1

    payload = {
        'title': title,
        'body': body,
        'userId': userId
    }

    response = post_api_client.add_post(payload)
    assert response.status_code == 201
    validated_response = PostModel(**response.json())
    assert validated_response.userId == userId
    assert validated_response.title == title
    assert validated_response.body == body

@pytest.mark.parametrize('post_id', [0, -1, 101, 'abc'],ids=['Id zero', 'Id negative number', 'Id above max', 'Id letters'])
def test_get_post_not_found(post_api_client, post_id):
    response = post_api_client.get_post_by_id(post_id)

    assert response.status_code == 404

    assert response.json() == {}


@pytest.mark.xfail(reason='Test server accepts empty payload bug')
def test_create_post_empty_payload(post_api_client):
    payload = {}

    response = post_api_client.add_post(payload)

    assert response.status_code == 400


def test_get_posts_by_user_id_success(post_api_client):
    response = post_api_client.get_posts_by_user_id(7)

    assert response.status_code == 200

    response_json = response.json()

    assert isinstance(response_json, list)
    assert len(response_json) > 0

    for post in response_json:
        validated_response = PostModel(**post)

        assert validated_response.userId == 7


def test_get_posts_by_nonexistent_user_id_returns_empty_list(post_api_client):
    response = post_api_client.get_posts_by_user_id(99999)

    assert response.status_code == 200

    response_json = response.json()

    assert response_json == []

