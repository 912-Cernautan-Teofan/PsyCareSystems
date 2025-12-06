# FR7, FR22, FR23, FR24
Feature: Crisis alert handling
    As a patient or therapist
    I want crisis situations to trigger alerts and be reviewable
    So that urgent risks are handled quickly and safely

    # FR22
    Scenario: Patient flags an entry as crisis
        Given a patient is logged into the system
        When the patient flags a journal entry as crisis
        Then the system should mark the entry as crisis

    # FR7 + FR23
    Scenario: System triggers a crisis alert when crisis is reported
        Given a patient is logged into the system
        When the patient reports a crisis through the dedicated control
        Then the system should send a crisis alert to the assigned therapist

    # FR23
    Scenario: Crisis alert notification is sent to therapist
        Given a therapist is logged into the system
        When a crisis is reported by patient "John Doe"
        Then the system should deliver a high-priority notification

    # FR24
    Scenario: Crisis alerts are stored for audit
        Given a therapist is logged into the system
        When the therapist checks the crisis alert log
        Then the system should display all past crisis alerts
