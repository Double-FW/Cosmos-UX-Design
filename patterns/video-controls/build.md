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

Build Media Player Controls (the Video Controls package) to make audio and video playback, seeking and applicable access services operable. Help people start, pause and seek through audio or video, control its sound and reach the available access services. For audio-only content, include an independently reachable transcript for prerecorded speech or meaningful sound, a named player, and only applicable controls. For live media, respect the actual seekable window. Start with native browser controls. If you build a custom player, keep its most-used actions easy to find and preserve access when the enhancement fails. Use Accessible Interactive Media Control for broader media interaction and input guidance.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Video Controls matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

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
    Scenario: Start a paused video
      Given a custom player can start, pause and mute a short video and receives native state updates
      When the person activates Play with the keyboard
      Then playback starts
      And the control identifies Pause as the next action
      And its visible label, accessible name and icon agree with playback state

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
  Scenario: Return to faded video controls
    Given a custom player fades controls and can be revisited by keyboard and touch
    When the person returns to the player by keyboard or touch
    Then controls can be revealed without hover
    And focused controls stay visible

  @VIDEO-CONTROLS-06
  Scenario: Load a paused video
    Given autoplay is off
    When the page loads
    Then the video stays paused and silent

  @VIDEO-CONTROLS-07
  Scenario: Start opted-in autoplay
    Given the product offers opt-in autoplay and a persistent off setting, and autoplay is enabled
    When the person reloads
    Then opted-in playback starts muted

  @VIDEO-CONTROLS-08
  Scenario: Finish a video with automatic continuation off
    Given a short video has optional loop or auto-next and both are initially off
    When the clip finishes
    Then the default is one play-through
    And focus remains usable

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

  @VIDEO-CONTROLS-14
    Scenario: Pause a playing video
      Given the same custom player is playing after keyboard activation
      When the person activates Pause
      Then playback pauses
      And the control identifies Play as the next action
      And focus remains visible
      And the person can continue out of the player using the keyboard

  @VIDEO-CONTROLS-15
  Scenario: Use video controls in changed display settings
    Given a custom player has labels, states, slider parts and controls
    When the person uses the player
    Then labels, states, slider parts and focus remain distinguishable
    And targets stay usable

  @VIDEO-CONTROLS-24
  Scenario: Move a pointer across a paused video
    Given autoplay is off and a paused video is in view
    When the person moves the pointer across the video
    Then the video stays paused and silent

  @VIDEO-CONTROLS-25
  Scenario: Focus paused video controls
    Given autoplay is off and a paused video is in view
    When the person tabs into its controls
    Then the video stays paused and silent

  @VIDEO-CONTROLS-26
  Scenario: Return to a paused video by scrolling
    Given autoplay is off and a paused video was scrolled out of view
    When the person scrolls it back into view
    Then the video stays paused and silent

  @VIDEO-CONTROLS-16
  Scenario: Start a paused video
    Given autoplay is off and the video is paused
    When the person activates Play
    Then playback starts and the control reflects its state

  @VIDEO-CONTROLS-17
  Scenario: Keep a video paused during navigation
    Given the person has paused an opted-in video
    When the person navigates away from and back to the video
    Then the paused video stays paused

  @VIDEO-CONTROLS-18
  Scenario: Turn autoplay off
    Given autoplay was enabled and the person has turned its persistent setting off
    When the person reloads
    Then playback does not start automatically on load

  @VIDEO-CONTROLS-19
  Scenario: Load video with reduced motion
    Given autoplay is offered and reduced motion is enabled
    When the person reloads the page
    Then playback does not start automatically on load

  @VIDEO-CONTROLS-20
  Scenario: Start an informational video manually
    Given an informational video has not started automatically
    When the person activates Play
    Then the informational video starts

  @VIDEO-CONTROLS-21
  Scenario: Use an opted-in playback mode
    Given a video offers loop or automatic next playback and the person has opted in
    When the active mode operates
    Then the mode behaves as labelled
    And focus remains usable

  @VIDEO-CONTROLS-22
  Scenario: Pause a pending playback start
    Given a video is near its end or an auto-next countdown is pending
    When the person pauses
    Then any pending start is cancelled
    And focus remains usable

  @VIDEO-CONTROLS-23
  Scenario: Finish another video after auto-next is turned off
    Given auto-next was turned off and the person navigated to another video
    When that video finishes
    Then the next item waits for activation
    And focus remains usable
 
  @VIDEO-CONTROLS-27
  Scenario: Use an audio recording and its independent transcript
    Given an audio-only recording of speech has native controls and an adjacent transcript link
    When scripts are blocked or enhancement fails
    Then the named native player remains operable if the media loads
    And the transcript remains reachable independently
    When the source fails
    Then the failure and available recovery are clear
    And the transcript remains reachable

  @VIDEO-CONTROLS-28
  Scenario: Control audible audio without unexpected playback
    Given a paused audio recording has autoplay off and supported volume or speed controls
    When the page loads and the person focuses, hovers or scrolls past the audio
    Then audio remains silent and paused
    When the person activates Play, changes an available control, pauses, moves away and returns
    Then the actual state and control names or values agree
    And paused audio does not restart

  @VIDEO-CONTROLS-29
  Scenario: Seek recorded and live audio within the available range
    Given a recording with known duration and live streams with and without a seekable window
    When the person seeks using supported keyboard, touch or pointer inputs
    Then the recording position and duration agree
    And the live player permits seeking only within its actual seekable window
    And unavailable seeking is not offered as operative
    And routine time changes are not repeatedly announced

  @VIDEO-CONTROLS-30
  Scenario: Identify multiple players and available access services
    Given two named players include an audio recording and a video with access services and independent alternatives
    When the person navigates between players and changes an offered service
    Then the players are distinguishable and only applicable controls are offered
    And the selected state agrees with actual media output
    When the offered service fails
    Then the failure is clear and independent alternatives remain reachable
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Playback and sound](guide.md#playback-and-sound)
- [Looping and playing the next video](guide.md#looping-and-playing-the-next-video)
- [Seek through the video](guide.md#seek-through-the-video)
- [Audio-only player](guide.md#audio-only-player)
- [Available media access services](guide.md#available-media-access-services)

## Verification and acceptance

Apply pressed-state checks only to stable-label toggles. For changing action labels check the name after each state transition. Verify track controls and whether the media alternatives convey their content as separate checks. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Start, pause, seek and change tracks and verify fallback, captions and relevant visual information. Automated checks can collect Playback state, current time and track presence. For agent-assisted review retain before and after observations. Human judgement: Can the person find and retain control of playback and access the media’s meaning?

- `VIDEO-CONTROLS-01` · [Guide procedure and expected result](guide.md#video-controls-01)
- `VIDEO-CONTROLS-02` · Play and then Pause continuously on the same player using the keyboard; capture media state, labels, icon and focus after each action. Check that keyboard navigation can leave the player. Control order and mute/unmute are covered by the existing separate scenarios.  [Guide procedure and expected result](guide.md#video-controls-02)
- `VIDEO-CONTROLS-03` · [Guide procedure and expected result](guide.md#video-controls-03)
- `VIDEO-CONTROLS-04` · [Guide procedure and expected result](guide.md#video-controls-04)
- `VIDEO-CONTROLS-05` · Wait for controls to fade; return by keyboard and touch. Repeat in forced colours and check enlarged text and narrow layouts separately.  [Guide procedure and expected result](guide.md#video-controls-05)
- `VIDEO-CONTROLS-06` · On the same player with autoplay off, load the page, move the pointer across the video, Tab into controls, scroll out and back, then activate Play. Check paused and silent state until Play, followed by playback and control state.  [Guide procedure and expected result](guide.md#video-controls-06)
- `VIDEO-CONTROLS-07` · On the same player enable opt-in autoplay and reload; pause, move focus and scroll away and back; turn autoplay off and reload. In a separate run reload with reduced motion. Check Play for informational video.  [Guide procedure and expected result](guide.md#video-controls-07)
- `VIDEO-CONTROLS-08` · On the same player let a clip finish with loop and auto-next off. Test available modes separately, pause near the end or during a countdown, then turn auto-next off, navigate to another video and let it finish. Check focus throughout.  [Guide procedure and expected result](guide.md#video-controls-08)
- `VIDEO-CONTROLS-09` · [Guide procedure and expected result](guide.md#video-controls-09)
- `VIDEO-CONTROLS-10` · Check the visual and keyboard order in a custom player. [Playback and sound](guide.md#playback-and-sound)
- `VIDEO-CONTROLS-11` and `VIDEO-CONTROLS-12` · Mute and unmute a clip with audible sound. Check the sound, visible label, accessible name and icon after each action. [Playback and sound](guide.md#playback-and-sound)
- `VIDEO-CONTROLS-13` · With reduced motion enabled, reload an informational video, confirm it does not start automatically, then activate Play and confirm that it starts. [Playback and sound](guide.md#playback-and-sound)

- `VIDEO-CONTROLS-14` · Use the verification sequence for `VIDEO-CONTROLS-02` above.

- `VIDEO-CONTROLS-15` · Use the verification sequence for `VIDEO-CONTROLS-05` above.

- `VIDEO-CONTROLS-24` · Use the verification sequence for `VIDEO-CONTROLS-06` above.

- `VIDEO-CONTROLS-25` · Use the verification sequence for `VIDEO-CONTROLS-06` above.

- `VIDEO-CONTROLS-26` · Use the verification sequence for `VIDEO-CONTROLS-06` above.

- `VIDEO-CONTROLS-16` · Use the verification sequence for `VIDEO-CONTROLS-06` above.

- `VIDEO-CONTROLS-17` · Use the verification sequence for `VIDEO-CONTROLS-07` above.

- `VIDEO-CONTROLS-18` · Use the verification sequence for `VIDEO-CONTROLS-07` above.

- `VIDEO-CONTROLS-19` · Use the verification sequence for `VIDEO-CONTROLS-07` above.

- `VIDEO-CONTROLS-20` · Use the verification sequence for `VIDEO-CONTROLS-07` above.

- `VIDEO-CONTROLS-21` · Use the verification sequence for `VIDEO-CONTROLS-08` above.

- `VIDEO-CONTROLS-22` · Use the verification sequence for `VIDEO-CONTROLS-08` above.

- `VIDEO-CONTROLS-23` · Use the verification sequence for `VIDEO-CONTROLS-08` above.

- `VIDEO-CONTROLS-27` · [Guide procedure and expected result](guide.md#video-controls-27)
- `VIDEO-CONTROLS-28` · [Guide procedure and expected result](guide.md#video-controls-28)
- `VIDEO-CONTROLS-29` · [Guide procedure and expected result](guide.md#video-controls-29)
- `VIDEO-CONTROLS-30` · [Guide procedure and expected result](guide.md#video-controls-30)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
