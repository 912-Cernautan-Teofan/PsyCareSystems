from behave import given, when, then

# FR22
@when("the patient flags a journal entry as crisis")
def step_when_flag_crisis(context):
    # Missing implementation
    context.crisis_flagged = False

@then("the system should mark the entry as crisis")
def step_then_mark_crisis(context):
    assert context.crisis_flagged is True, "Entry was not marked as crisis"

# FR7 + FR23
@when("the patient reports a crisis through the dedicated control")
def step_when_patient_reports_crisis(context):
    # Missing implementation
    context.alert_triggered = False

@then("the system should send a crisis alert to the assigned therapist")
def step_then_alert_sent(context):
    assert context.alert_triggered is True, "Crisis alert was not triggered"

# FR23
@when('a crisis is reported by patient "{patient}"')
def step_when_crisis_reported_by_patient(context, patient):
    context.patient = patient
    # Missing implementation
    context.notification_sent = False

@then("the system should deliver a high-priority notification")
def step_then_notification(context):
    assert context.notification_sent is True, "High-priority notification was not delivered"

# FR24
@when("the therapist checks the crisis alert log")
def step_when_check_log(context):
    # Missing implementation
    context.log_available = False

@then("the system should display all past crisis alerts")
def step_then_display_log(context):
    assert context.log_available is True, "Crisis alert log was not displayed"
