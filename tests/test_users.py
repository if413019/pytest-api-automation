import pytest
import allure
from faker import Faker

fake = Faker()

@allure.epic("JSONPlaceholder API")
@allure.feature("Users Management")
class TestUsers:
    
    @allure.story("Get all users")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.api
    def test_get_all_users(self, api_client):
        with allure.step("Get all users from API"):
            response = api_client.get("/users")
        
        with allure.step("Verify response status and structure"):
            assert response.status_code == 200
            users = response.json()
            assert len(users) == 10
            required_fields = ['id', 'name', 'username', 'email', 'address', 'phone', 'website', 'company']
            assert all(key in users[0] for key in required_fields)
    
    @allure.story("Get single user")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.api
    def test_get_single_user(self, api_client):
        user_id = 1
        with allure.step(f"Get user with ID {user_id}"):
            response = api_client.get(f"/users/{user_id}")
        
        with allure.step("Verify user details"):
            assert response.status_code == 200
            user = response.json()
            assert user['id'] == user_id
            assert 'name' in user
            assert 'email' in user
            assert '@' in user['email']
    
    @allure.story("Get user posts")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.api
    def test_get_user_posts(self, api_client):
        user_id = 1
        with allure.step(f"Get posts for user {user_id}"):
            response = api_client.get(f"/users/{user_id}/posts")
        
        with allure.step("Verify user posts"):
            assert response.status_code == 200
            posts = response.json()
            assert len(posts) > 0
            assert all(post['userId'] == user_id for post in posts)
    
    @allure.story("Get user albums")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.api
    def test_get_user_albums(self, api_client):
        user_id = 1
        with allure.step(f"Get albums for user {user_id}"):
            response = api_client.get(f"/users/{user_id}/albums")
        
        with allure.step("Verify user albums"):
            assert response.status_code == 200
            albums = response.json()
            assert len(albums) > 0
            assert all(album['userId'] == user_id for album in albums)
    
    @allure.story("Create new user")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.api
    def test_create_user(self, api_client):
        new_user = {
            'name': fake.name(),
            'username': fake.user_name(),
            'email': fake.email(),
            'address': {
                'street': fake.street_address(),
                'suite': fake.secondary_address(),
                'city': fake.city(),
                'zipcode': fake.zipcode(),
                'geo': {
                    'lat': str(fake.latitude()),
                    'lng': str(fake.longitude())
                }
            },
            'phone': fake.phone_number(),
            'website': fake.domain_name(),
            'company': {
                'name': fake.company(),
                'catchPhrase': fake.catch_phrase(),
                'bs': fake.bs()
            }
        }
        
        with allure.step("Create new user"):
            response = api_client.post("/users", json=new_user)
        
        with allure.step("Verify user creation"):
            assert response.status_code == 201
            created_user = response.json()
            assert created_user['name'] == new_user['name']
            assert created_user['email'] == new_user['email']
            assert 'id' in created_user