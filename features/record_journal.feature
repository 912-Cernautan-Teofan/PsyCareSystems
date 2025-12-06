# FR1
Feature: Record daily journal entries
    As a patient
    I want to record my daily mood, thoughts, and emotions
    So that I can track my mental well-being over time

    Scenario: Patient successfully records a text journal entry
        Given a patient is logged into the system
        When the patient submits a journal entry with a text "I felt good today"
        Then the system should save the journal entry

    Scenario: Patient records a mood using an emoji
        Given a patient is logged into the system
        When the patient submits a journal entry with emoji ":)"
        Then the system should save the journal entry

    Scenario: Patient successfully records an audio journal entry
        Given a patient is logged into the system
        When the patient submits an audio journal entry
        Then the system should save the audio entry