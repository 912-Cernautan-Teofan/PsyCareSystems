Feature: View journal history
    As a patient or therapist
    I want to view past journal entries
    So that I can track progress over time

    # FR11
    Scenario: Patient views their journal history for a selected period
        Given a patient is logged into the system
        When the patient requests their journal history for "last 7 days"
        Then the system should display the journal entries

    # FR12
    Scenario: Therapist views a patient's journal history
        Given a therapist is logged into the system
        And the patient has granted access
        When the therapist views the patient's journal history
        Then the system should display the journal entries
