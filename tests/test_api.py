import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://devsfit.vvdntech.com/api-node"

COMMON_HEADERS = {}

# ==================== TEST FUNCTIONS ====================
def test_tc001_successfully_fetch_test_cases_with_valid_userid_and_projectid():
    """
    Test ID: TC001
    Name: Successfully fetch test cases with valid userId and projectId
    Expected Behavior: Asserts that the API returns a 200 status and the correct success response.
    """
    url = f"{BASE_URL}/testcases/getTestCasesBasedOnProject"
    headers = {**COMMON_HEADERS}
    query_params = {
      "userId": "1",
      "projectId": "project_1"
    }
    response = requests.get(url, headers=headers, params=query_params)
    assert response.status_code == 200
    expected_response = {
      "success": True,
      "message": "Success",
      "data": []
    }
    assert response.json() == expected_response

def test_tc002_attempt_to_fetch_test_cases_without_providing_projectid():
    """
    Test ID: TC002
    Name: Attempt to fetch test cases without providing projectId
    Expected Behavior: Asserts that the API returns a 400 status and a missing parameter error.
    """
    url = f"{BASE_URL}/testcases/getTestCasesBasedOnProject"
    headers = {**COMMON_HEADERS}
    query_params = {
      "userId": "1"
    }
    response = requests.get(url, headers=headers, params=query_params)
    assert response.status_code == 400
    expected_response = {
      "success": False,
      "message": "Missing query params: projectId, userId"
    }
    assert response.json() == expected_response

def test_tc003_attempt_to_fetch_test_cases_without_providing_userid():
    """
    Test ID: TC003
    Name: Attempt to fetch test cases without providing userId
    Expected Behavior: Asserts that the API returns a 400 status and a missing parameter error.
    """
    url = f"{BASE_URL}/testcases/getTestCasesBasedOnProject"
    headers = {**COMMON_HEADERS}
    query_params = {
      "projectId": "project_1"
    }
    response = requests.get(url, headers=headers, params=query_params)
    assert response.status_code == 400
    expected_response = {
      "success": False,
      "message": "Missing query params: projectId, userId"
    }
    assert response.json() == expected_response

def test_tc004_attempt_to_fetch_test_cases_with_no_query_parameters():
    """
    Test ID: TC004
    Name: Attempt to fetch test cases with no query parameters
    Expected Behavior: Asserts that the API returns a 400 status and a missing parameter error.
    """
    url = f"{BASE_URL}/testcases/getTestCasesBasedOnProject"
    headers = {**COMMON_HEADERS}
    query_params = {}
    response = requests.get(url, headers=headers, params=query_params)
    assert response.status_code == 400
    expected_response = {
      "success": False,
      "message": "Missing query params: projectId, userId"
    }
    assert response.json() == expected_response

def test_tc005_verify_server_error_response_when_an_unexpected_error_occurs():
    """
    Test ID: TC005
    Name: Verify server error response when an unexpected error occurs
    Expected Behavior: Asserts that the API returns a 500 status and a generic server error message.
    """
    url = f"{BASE_URL}/testcases/getTestCasesBasedOnProject"
    headers = {**COMMON_HEADERS}
    query_params = {
      "userId": "1",
      "projectId": "project_1"
    }
    response = requests.get(url, headers=headers, params=query_params)
    assert response.status_code == 500
    expected_response = {
      "success": False,
      "message": "Internal server error"
    }
    assert response.json() == expected_response