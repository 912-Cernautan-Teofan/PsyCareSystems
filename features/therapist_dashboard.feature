# FR3, FR13, FR14
Feature: Therapist patient dashboard
    As a psychologist
    I want to access a dashboard with patient summaries and notes
    So that I can review progress and update clinical information efficiently

    # FR3
    Scenario: Therapist accesses a patient's dashboard
        Given a therapist is logged into the system
        When the therapist opens the dashboard for patient "John Doe"
        Then the system should display the patient's dashboard

    # FR13
    Scenario: System displays recent entries and session data
        Given a therapist is logged into the system
        When the therapist views the summary section for patient "John Doe"
        Then the system should show recent journal entries and task completion status

    # FR14
    Scenario: Therapist creates new clinical notes
        Given a therapist is logged into the system
        When the therapist creates a new clinical note with text "Patient showed improvement"
        Then the system should save the clinical note

    # FR14 (edit case)
    Scenario: Therapist edits existing clinical notes
        Given a therapist is logged into the system
        When the therapist edits an existing clinical note to "Updated note content"
        Then the system should save the updated note
