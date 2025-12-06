from behave import given

@given("a patient is logged into the system")
def step_given_patient_logged(context):
    context.logged_in = True
    assert context.logged_in is True

@given("a therapist is logged into the system")
def step_given_therapist_logged(context):
    context.logged_in = True
    assert context.logged_in is True
