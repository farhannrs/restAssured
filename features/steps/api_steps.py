import requests
import random
import time
from behave import given, when, then

BASE_URL = "https://automation-backend-ec08fe65847a.herokuapp.com/api/v1"

@given('I send POST request to login with email "{email}" and password "{password}"')
def step_invalid_login(context, email, password):

    payload = {
        "email": email,
        "password": password
    }

    context.response = requests.post(
        f"{BASE_URL}/auth/login",
        json=payload
    )


@then('I should see message "{expected_message}"')
def step_validate_message(context, expected_message):

    response_json = context.response.json()
    assert response_json["message"] == expected_message


@given('I send POST request to create agency without token')
def step_create_without_token(context):

    payload = {
        "name": "Test",
        "address": "some value",
        "phone": "1234567890",
        "email": "test@test.com"
    }

    context.response = requests.post(
        f"{BASE_URL}/agencies/add",
        json=payload
    )


@given('I login with valid email "{email}" and password "{password}"')
def step_valid_login(context, email, password):

    payload = {
        "email": email,
        "password": password
    }

    response = requests.post(
        f"{BASE_URL}/auth/login",
        json=payload,
        headers={"Content-Type": "application/json"}
    )



    assert response.status_code == 200, "Login failed"

    response_json = response.json()

    assert "tokens" in response_json, "Token missing in login response"

    context.token = response_json["tokens"]["access"]["token"]


@given('I create agency with token')
def step_create_with_token(context):

    context.name = "tester"

    # Generate unique email
    unique_id = str(int(time.time())) + str(random.randint(100,999))
    context.email = f"tester{unique_id}@gmail.com"

    payload = {
        "name": context.name,
        "address": "some value",
        "phone": "1264897",
        "email": context.email
    }

    headers = {
        "Authorization": f"Bearer {context.token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        f"{BASE_URL}/agencies/add",
        json=payload,
        headers=headers
    )

    # print("CREATE STATUS:", response.status_code)
    # print("CREATE RESPONSE:", response.text)

    assert response.status_code == 200, f"Create failed: {response.text}"

    response_json = response.json()
    context.agency_id = response_json["agency"]["id"]

@when('I fetch agency by id')
def step_get_by_id(context):

    headers = {
        "Authorization": f"Bearer {context.token}"
    }

    context.response = requests.get(
        f"{BASE_URL}/agencies/{context.agency_id}",
        headers=headers
    )


@then('The agency details should match created data')
def step_validate_created_data(context):

    assert context.response.status_code == 200 , "invalid login or status code"

    response_json = context.response.json()

    agency = response_json["response"]

    assert agency["name"] == context.name
    assert agency["email"] == context.email
    assert agency["address"] == "some value"
    assert agency["phone"] == "1264897"