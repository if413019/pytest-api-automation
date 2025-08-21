import pytest
import allure
from faker import Faker

fake = Faker()

@allure.epic("JSONPlaceholder API")
@allure.feature("Posts Management")
class TestPosts:
    
    @allure.story("Get all posts")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.api
    def test_get_all_posts(self, api_client):
        with allure.step("Get all posts from API"):
            response = api_client.get("/posts")
        
        with allure.step("Verify response status and structure"):
            assert response.status_code == 200
            posts = response.json()
            assert len(posts) == 100
            assert all(key in posts[0] for key in ['userId', 'id', 'title', 'body'])
    
    @allure.story("Get single post")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.api
    def test_get_single_post(self, api_client):
        post_id = 1
        with allure.step(f"Get post with ID {post_id}"):
            response = api_client.get(f"/posts/{post_id}")
        
        with allure.step("Verify post details"):
            assert response.status_code == 200
            post = response.json()
            assert post['id'] == post_id
            assert 'userId' in post
            assert 'title' in post
            assert 'body' in post
    
    @allure.story("Create new post")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.api
    def test_create_post(self, api_client):
        new_post = {
            'title': fake.sentence(),
            'body': fake.text(),
            'userId': fake.random_int(min=1, max=10)
        }
        
        with allure.step("Create new post"):
            response = api_client.post("/posts", json=new_post)
        
        with allure.step("Verify post creation"):
            assert response.status_code == 201
            created_post = response.json()
            assert created_post['title'] == new_post['title']
            assert created_post['body'] == new_post['body']
            assert created_post['userId'] == new_post['userId']
            assert 'id' in created_post
    
    @allure.story("Update existing post")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.api
    def test_update_post(self, api_client):
        post_id = 1
        updated_post = {
            'id': post_id,
            'title': fake.sentence(),
            'body': fake.text(),
            'userId': 1
        }
        
        with allure.step(f"Update post with ID {post_id}"):
            response = api_client.put(f"/posts/{post_id}", json=updated_post)
        
        with allure.step("Verify post update"):
            assert response.status_code == 200
            post = response.json()
            assert post['id'] == post_id
            assert post['title'] == updated_post['title']
            assert post['body'] == updated_post['body']
    
    @allure.story("Delete post")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.api
    def test_delete_post(self, api_client):
        post_id = 1
        
        with allure.step(f"Delete post with ID {post_id}"):
            response = api_client.delete(f"/posts/{post_id}")
        
        with allure.step("Verify post deletion"):
            assert response.status_code == 200
    
    @allure.story("Get non-existent post")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.regression
    @pytest.mark.api
    def test_get_nonexistent_post(self, api_client):
        post_id = 9999
        
        with allure.step(f"Attempt to get non-existent post with ID {post_id}"):
            response = api_client.get(f"/posts/{post_id}")
        
        with allure.step("Verify 404 response"):
            assert response.status_code == 404