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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L30) to select additional checks.

```gherkin
Feature: Video Controls

  @VIDEO-CONTROLS-01
  Scenario: Native controls remain usable when media loads
    Given a video has native baseline controls and the host can simulate a missing media source
    When the tester follows this procedure: Block scripts and reload. Repeat with an enhancement failure. Simulate an unavailable media source.
    Then Native controls remain usable when media loads. A media error is clear and any supplied alternative stays reachable. Uninitialised controls do not appear.

  @VIDEO-CONTROLS-02
  Scenario: Play/Pause comes first and Mute/Unmute comes next where present
    Given a custom player can start, pause and mute a short video and receives native state updates
    When the tester follows this procedure: Tab into the custom controls, start and pause playback, mute and unmute, then let playback end. Where available, change state using platform controls as well.
    Then Play/Pause comes first and Mute/Unmute comes next where present. The control label, accessible name, icon and playback state agree. The final playback action is Play. Focus remains visible and can leave the player.

  @VIDEO-CONTROLS-03
  Scenario: On/off controls for available services are easy to find
    Given the fixture provides captions and either an audio-description track or a described version
    When the tester follows this procedure: Enable and disable captions and audio description. Check alternate tracks or the described version if provided.
    Then On/off controls for available services are easy to find. The selected state agrees with what is shown or heard. Captions are legible, synchronised and clear of the controls.

  @VIDEO-CONTROLS-04
  Scenario: The video moves to the requested position within the available range
    Given a seekable clip has known start, midpoint and duration
    When the tester follows this procedure: Seek by keyboard, touch and pointer. With a screen reader, check the value before and after seeking, and listen during normal playback.
    Then The video moves to the requested position within the available range. Visible and accessible elapsed time and duration agree. Continuous playback does not create repeated live announcements.

  @VIDEO-CONTROLS-05
  Scenario: Controls can be revealed without hover
    Given a custom player fades controls and can be revisited by keyboard and touch
    When the tester follows this procedure: Wait for controls to fade, then return to the player by keyboard and touch. Enable forced colours and repeat. Check enlarged text and narrow layouts separately.
    Then Controls can be revealed without hover. Focused controls stay visible. Labels, states, slider parts and focus remain distinguishable and targets stay usable.

  @VIDEO-CONTROLS-06
  Scenario: The video stays paused and silent until Play is activated
    Given autoplay is off and a paused video is in view
    When the tester follows this procedure: With autoplay off, load the page, move the pointer across the video, Tab into its controls and scroll it out of view and back. Then activate Play.
    Then The video stays paused and silent until Play is activated. Playback starts and the control reflects its state.

  @VIDEO-CONTROLS-07
  Scenario: Opted-in playback starts muted
    Given the product offers opt-in autoplay and a persistent off setting
    When the tester follows this procedure: If opt-in autoplay is supported, enable it and reload. Pause the video, move focus away and scroll away and back. Turn autoplay off and reload. In a separate run, reload with reduced motion enabled.
    Then Opted-in playback starts muted. A paused video stays paused during navigation within the page. Turning autoplay off or enabling reduced motion prevents automatic starts on load. The Play control remains usable for informational video.

  @VIDEO-CONTROLS-08
  Scenario: The default is one play-through
    Given a short video has optional loop or automatic next playback and both are initially off
    When the tester follows this procedure: Let a clip finish with loop and auto-next off. Where those options exist, test them separately. Pause near the end or during any auto-next countdown. Turn auto-next off, navigate to another video and let it finish.
    Then The default is one play-through. Each opted-in mode behaves as labelled. Pausing cancels any pending start. The next item waits for activation after opt-out, and focus remains usable throughout.

  @VIDEO-CONTROLS-09
  Scenario: Feedback is perceivable, controls reflect the actual state and the available recovery action is clear
    Given the fixture can hold a playback request in a buffering state and then fail it
    When the tester follows this procedure: Interrupt playback or seek with buffering, then simulate a playback failure.
    Then Feedback is perceivable, controls reflect the actual state and the available recovery action is clear.
```

## Retrieval pack

- [Markup](../Video%20Controls.md#markup) — which structure and relationships does the variant need?
- [Layout](../Video%20Controls.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Video%20Controls.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Video%20Controls.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Playback and sound](../Video%20Controls.md#playback-and-sound)
- [Looping and playing the next video](../Video%20Controls.md#looping-and-playing-the-next-video)
- [Seek through the video](../Video%20Controls.md#seek-through-the-video)

## Verification and acceptance

Apply pressed-state checks only to stable-label toggles. For changing action labels check the name after each state transition. Verify track controls and whether the media alternatives convey their content as separate checks. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Start, pause, seek and change tracks and verify fallback, captions and relevant visual information. Automated checks can collect Playback state, current time and track presence. For agent-assisted review retain before and after observations. Human judgement: Can the person find and retain control of playback and access the media’s meaning?

- `VIDEO-CONTROLS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L108)
- `VIDEO-CONTROLS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L109)
- `VIDEO-CONTROLS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L110)
- `VIDEO-CONTROLS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L111)
- `VIDEO-CONTROLS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L112)
- `VIDEO-CONTROLS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L113)
- `VIDEO-CONTROLS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L114)
- `VIDEO-CONTROLS-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L115)
- `VIDEO-CONTROLS-09` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L116)

Use the [manual and ACT procedures](../Video%20Controls.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
