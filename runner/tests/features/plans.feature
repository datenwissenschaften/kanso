Feature: The runner picks the next step of RetroSpeedLab's implementation plans
  RetroSpeedLab's maintainer agent works docs/*-implementation-plan.md one step per session.
  The runner decides which step comes next; the owner steers it.

  Background:
    Given RetroSpeedLab's plans "suite" from November and "music-ab" from December on main

  Scenario: The oldest plan goes first
    When the runner looks for the next step
    Then it picks "2. **Media pipeline:** needs librosa." of "suite"

  Scenario: Steps tagged (owner) are never worked
    Given every step of "suite" is tagged (owner)
    When the runner looks for the next step
    Then it picks the split request of "music-ab"

  Scenario: The plan in work goes on before an older one
    Given "music-ab" is the plan in work
    When the runner looks for the next step
    Then it picks the split request of "music-ab"

  Scenario: The owner's choice goes before the plan in work
    Given "music-ab" is the plan in work
    And the owner asked for "suite" first
    When the runner looks for the next step
    Then it picks "2. **Media pipeline:** needs librosa." of "suite"

  Scenario: A stopped plan waits until the owner restarts it
    Given "suite" stopped after failing steps
    When the runner looks for the next step
    Then it picks the split request of "music-ab"
