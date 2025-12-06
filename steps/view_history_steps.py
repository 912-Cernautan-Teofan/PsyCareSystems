from behave import given, when, then

@given("the patient has granted access")
def step_patient_granted(context):
    context.access_granted = True

@when('the patient requests their journal history for "{period}"')
def step_patient_requests_history(context, period):
    context.request_period = period
    context.history_displayed = False

@when("the therapist views the patient's journal history")
def step_therapist_views_history(context):
    context.history_displayed = False

@then("the system should display the journal entries")
def step_display_history(context):
    assert context.history_displayed is True, "History not displayed (implementation missing)"
