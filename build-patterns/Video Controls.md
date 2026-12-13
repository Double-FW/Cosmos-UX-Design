---
title: "Build Video Controls"
description: "Specify and verify the Video Controls pattern in the host interface."
---

# Build Video Controls

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Video Controls to make playback, seeking, captions and audio description operable. Help people start, pause and seek through a video, control its sound and reach the available access services. Start with native browser controls. If you build a custom player, keep its most-used actions easy to find and preserve access when the enhancement fails. Use Accessible Interactive Media Control for broader media interaction and input guidance.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Video Controls matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Video Controls

  @VIDEO-CONTROLS-01
  Scenario: Use the player without enhancement
    Given a video has native baseline controls and custom enhancement may fail
    When the person opens the page with scripts blocked or the enhancement fails
    Then native controls remain usable if the media loads and uninitialised custom controls are not shown
    When the media source is unavailable
    Then the error is clear and any supplied alternative remains reachable

  @VIDEO-CONTROLS-02
  Scenario: Play/Pause comes first and Mute/Unmute comes next where present
    Given a custom player can start, pause and mute a short video and receives native state updates
    When the person activates Play with the keyboard
    Then playback starts and the control identifies Pause as the next action
    And its visible label, accessible name and icon agree with the playback state
    When the person activates Pause
    Then playback pauses, the control identifies Play and focus remains visible
    And the person can continue out of the player using the keyboard.

  @VIDEO-CONTROLS-03
  Scenario: Choose available caption and description services
    Given a video offers captions and either audio description or a described version
    When the person turns an available service on or off
    Then its control is easy to find and its selected state agrees with what is shown or heard
    And captions remain legible, synchronised and clear of the controls

  @VIDEO-CONTROLS-04
  Scenario: Seek to a position
    Given a seekable clip has a known start, midpoint and duration
    When the person seeks using keyboard, touch or pointer
    Then the video moves to the requested position within its available range
    And the visible and accessible elapsed time and duration agree
    And ordinary playback does not repeatedly announce the changing time

  @VIDEO-CONTROLS-05
  Scenario: Controls can be revealed without hover
    Given a custom player fades controls and can be revisited by keyboard and touch
    When Wait for controls to fade, then return to the player by keyboard and touch. Enable forced colours and repeat. Check enlarged text and narrow layouts separately.
    Then Controls can be revealed without hover. Focused controls stay visible. Labels, states, slider parts and focus remain distinguishable and targets stay usable.

  @VIDEO-CONTROLS-06
  Scenario: The video stays paused and silent until Play is activated
    Given autoplay is off and a paused video is in view
    When With autoplay off, load the page, move the pointer across the video, Tab into its controls and scroll it out of view and back. Then activate Play.
    Then The video stays paused and silent until Play is activated. Playback starts and the control reflects its state.

  @VIDEO-CONTROLS-07
  Scenario: Opted-in playback starts muted
    Given the product offers opt-in autoplay and a persistent off setting
    When If opt-in autoplay is supported, enable it and reload. Pause the video, move focus away and scroll away and back. Turn autoplay off and reload. In a separate run, reload with reduced motion enabled.
    Then Opted-in playback starts muted. A paused video stays paused during navigation within the page. Turning autoplay off or enabling reduced motion prevents automatic starts on load. The Play control remains usable for informational video.

  @VIDEO-CONTROLS-08
  Scenario: The default is one play-through
    Given a short video has optional loop or automatic next playback and both are initially off
    When Let a clip finish with loop and auto-next off. Where those options exist, test them separately. Pause near the end or during any auto-next countdown. Turn auto-next off, navigate to another video and let it finish.
    Then The default is one play-through. Each opted-in mode behaves as labelled. Pausing cancels any pending start. The next item waits for activation after opt-out, and focus remains usable throughout.

  @VIDEO-CONTROLS-09
  Scenario: Respond to buffering or playback failure
    Given playback or seeking can be delayed by buffering and a request can fail
    When the interruption occurs
    Then feedback is perceivable and the controls reflect the actual playback state
    And the available recovery action is clear

  @VIDEO-CONTROLS-10
  Scenario: Find the main playback and sound controls
    Given a custom player offers Play/Pause and Mute/Unmute controls
    When the person navigates through its controls
    Then Play/Pause is first in the control sequence
    And Mute/Unmute is next

  @VIDEO-CONTROLS-11
  Scenario: Mute the video
    Given a custom player is playing video with sound and offers Mute
    When the person activates Mute
    Then the sound is muted
    And the control identifies Unmute as the next action
    And its visible label, accessible name and icon agree with the sound state

  @VIDEO-CONTROLS-12
  Scenario: Restore the sound
    Given a custom player is playing muted video and offers Unmute
    When the person activates Unmute
    Then the sound is restored
    And the control identifies Mute as the next action
    And its visible label, accessible name and icon agree with the sound state

  @VIDEO-CONTROLS-13
  Scenario: Start informational video with reduced motion enabled
    Given reduced motion is enabled and an informational video has not started automatically
    When the person activates Play
    Then the video starts
```

## Retrieval pack

- [Markup](../Video%20Controls.md#markup) — which structure and relationships does the variant need?
- [Layout](../Video%20Controls.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Video%20Controls.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Video%20Controls.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Playback and sound](../Video%20Controls.md#playback-and-sound)
- [Looping and playing the next video](../Video%20Controls.md#looping-and-playing-the-next-video)
- [Seek through the video](../Video%20Controls.md#seek-through-the-video)

## Verification and acceptance

Apply pressed-state checks only to stable-label toggles. For changing action labels check the name after each state transition. Verify track controls and whether the media alternatives convey their content as separate checks. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Start, pause, seek and change tracks and verify fallback, captions and relevant visual information. Automated checks can collect Playback state, current time and track presence. For agent-assisted review retain before and after observations. Human judgement: Can the person find and retain control of playback and access the media’s meaning?

- `VIDEO-CONTROLS-01` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-01)
- `VIDEO-CONTROLS-02` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-02)
- `VIDEO-CONTROLS-03` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-03)
- `VIDEO-CONTROLS-04` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-04)
- `VIDEO-CONTROLS-05` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-05)
- `VIDEO-CONTROLS-06` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-06)
- `VIDEO-CONTROLS-07` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-07)
- `VIDEO-CONTROLS-08` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-08)
- `VIDEO-CONTROLS-09` · [Guide procedure and expected result](../Video%20Controls.md#video-controls-09)
- `VIDEO-CONTROLS-10` · Check the visual and keyboard order in a custom player. [Playback and sound](../Video%20Controls.md#playback-and-sound)
- `VIDEO-CONTROLS-11` and `VIDEO-CONTROLS-12` · Mute and unmute a clip with audible sound. Check the sound, visible label, accessible name and icon after each action. [Playback and sound](../Video%20Controls.md#playback-and-sound)
- `VIDEO-CONTROLS-13` · With reduced motion enabled, reload an informational video, confirm it does not start automatically, then activate Play and confirm that it starts. [Playback and sound](../Video%20Controls.md#playback-and-sound)

Use the [manual and ACT procedures](../Video%20Controls.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
