from behave import given, when, then

@when('the patient submits a journal entry with a text "{text}"')
def step_when_submit_text(context, text):
    # Not implemented
    context.submitted_entry = text
    # Simulate missing implementation -> this intentionally will NOT save
    context.saved = False

@when('the patient submits a journal entry with emoji "{emoji}"')
def step_when_submit_emoji(context, emoji):
    context.submitted_entry = emoji
    context.saved = False

@when('the patient submits an audio journal entry')
def step_when_submit_audio(context):
    context.submitted_entry = "AUDIO_FILE"
    context.saved = False

@then("the system should save the journal entry")
def step_then_saved(context):
    assert context.saved is True, "Journal entry was not saved"

@then("the system should save the audio entry")
def step_then_saved(context):
    assert context.saved is True, "Audio journal entry was not saved"