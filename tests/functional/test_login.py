from pytest_bdd import scenarios, given, when, then

scenarios("../features/login.feature")

@given("the user is on the login page")
def on_login_page():
    pass

@when("they enter valid credentials")
def enter_valid_credentials():
    pass

@then("they are redirected to the dashboard")
def redirected_to_dashboard():
    pass

