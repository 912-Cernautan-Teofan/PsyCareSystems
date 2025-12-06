from behave import given, when, then

# FR3
@when('the therapist opens the dashboard for patient "{patient}"')
def step_when_open_dashboard(context, patient):
    context.requested_patient = patient
    # Missing implementation: dashboard is NOT displayed
    context.dashboard_displayed = False

@then("the system should display the patient's dashboard")
def step_then_dashboard(context):
    assert context.dashboard_displayed is True, "Dashboard was not displayed"

# FR13
@when('the therapist views the summary section for patient "{patient}"')
def step_when_view_summary(context, patient):
    context.requested_patient = patient
    # Missing implementation
    context.summary_available = False

@then("the system should show recent journal entries and task completion status")
def step_then_summary(context):
    assert context.summary_available is True, "Patient summary was not shown"

# FR14 - create
@when('the therapist creates a new clinical note with text "{note_text}"')
def step_when_create_clinical_note(context, note_text):
    context.note_text = note_text
    # Missing implementation
    context.note_saved = False

@then("the system should save the clinical note")
def step_then_note_saved(context):
    assert context.note_saved is True, "Clinical note was not saved"

# FR14 - edit
@when('the therapist edits an existing clinical note to "{updated_text}"')
def step_when_edit_clinical_note(context, updated_text):
    context.updated_note = updated_text
    # Missing implementation
    context.note_updated = False

@then("the system should save the updated note")
def step_then_note_updated(context):
    assert context.note_updated is True, "Updated clinical note was not saved"
