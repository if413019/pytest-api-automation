import pytest
import allure

@allure.epic("JSONPlaceholder API")
@allure.feature("Comments Management")
class TestComments:
    
    @allure.story("Get all comments")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.api
    def test_get_all_comments(self, api_client):
        with allure.step("Get all comments from API"):
            response = api_client.get("/comments")
        
        with allure.step("Verify response status and structure"):
            assert response.status_code == 200
            comments = response.json()
            assert len(comments) == 500
            required_fields = ['postId', 'id', 'name', 'email', 'body']
            assert all(key in comments[0] for key in required_fields)
    
    @allure.story("Get post comments")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.api
    def test_get_post_comments(self, api_client):
        post_id = 1
        with allure.step(f"Get comments for post {post_id}"):
            
            response = api_client.get(f"/posts/{post_id}/comments")
        
        with allure.step("Verify post comments"):
            assert response.status_code == 200
            comments = response.json()
            assert len(comments) == 5
            assert all(comment['postId'] == post_id for comment in comments)
    
    @allure.story("Get single comment")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.regression
    @pytest.mark.api
    def test_get_single_comment(self, api_client):
        comment_id = 1
        with allure.step(f"Get comment with ID {comment_id}"):
            response = api_client.get(f"/comments/{comment_id}")
        
        with allure.step("Verify comment details"):
            assert response.status_code == 200
            comment = response.json()
            assert comment['id'] == comment_id
            assert '@' in comment['email']
    
    @allure.story("Filter comments by email")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.regression
    @pytest.mark.api
    def test_filter_comments_by_email(self, api_client):
        email = "Eliseo@gardner.biz"
        with allure.step(f"Filter comments by email {email}"):
            response = api_client.get("/comments", params={"email": email})
        
        with allure.step("Verify filtered results"):
            assert response.status_code == 200
            comments = response.json()
            assert len(comments) == 1
            assert comments[0]['email'] == email