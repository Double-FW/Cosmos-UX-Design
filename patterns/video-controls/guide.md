---
title: "Video Controls"
description: "Help people operate audio and video players and use the available access services."
---

# Video Controls

Also known as **Media Player Controls**: the shared pattern for audio and video.

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Help people start, pause and seek through audio or video, control its sound and reach the available access services. Audio-only and video players share the playback contract; apply media-specific controls and alternatives only where relevant. Start with native browser controls. If you build a custom player, keep its most-used actions easy to find and preserve access when the enhancement fails. Use [Accessible Interactive Media Control](https://github.com/Double-FW/Inclusive-Media-Interfaces/blob/main/Accessible_Interactive_Media_Control.md) for broader media interaction and input guidance.

<span id="recommended-markup"></span>

## Markup

Start with the native video or audio element and its controls. Use labelled buttons and a labelled range input when adding custom controls.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

- Keep Play/Pause first in the custom player’s control sequence and Mute/Unmute next where the player offers it. Keep the remaining controls in visual and keyboard order. Use familiar symbols and clear labels. Give each control a visible focus indicator and enough room to select it by touch or pointer. See [Focus](../../practices/focus.md#focus-indication) and [pointer target guidance](../call-to-action/guide.md#give-pointer-users-room-to-activate-the-action).
- Keep on/off controls for captions and audio description in the main custom controls when those services are available. A menu can offer track, language or style choices. If audio description is provided through a separate video, offer a clearly labelled link beside the player. See [caption and subtitle guidance](https://github.com/Double-FW/Closed-Caption-Subtitles/blob/main/Closed_Caption_Subtitle_Guidelines.md) for preparing and displaying tracks.
- Let the timeline use the available width, and wrap controls in order when space narrows. Keep controls and captions from obscuring one another. Check the slider track, thumb, buttons and focus indicator in [forced colours](../../practices/colour-contrast-and-meaning.md#focus-and-icons-in-forced-colours). A native slider style is a useful fallback when a custom style loses its track or thumb.

<span id="recommended-behaviour"></span>

## Behaviour

### Playback and sound

Wait for the person to activate a clearly labelled Play control by default. Keep video paused on page load, pointer hover, keyboard focus and scrolling into view. People use those actions to navigate and read. Unexpected sound can mask screen reader speech, and unexpected motion can interrupt reading or make it harder to keep track of the page.

If the person explicitly opts in to autoplay, start muted and keep Pause, sound controls and the autoplay opt-out easy to reach. Muted playback still introduces motion. Keep sound off until the person chooses to hear it. Honour reduced motion by suppressing automatic starts and leaving the person free to start an informational video themselves.

### Looping and playing the next video

End playback after one pass and offer Replay or a clearly labelled choice of the next video. If you offer looping or auto-next, keep each off by default and make it easy to turn off. Pause must stop the current video and cancel any pending start. A paused video must stay paused when the person moves focus away or scrolls away and back. Turning off auto-next must prevent the next item from starting, including after navigation. Keep focus predictable and let people tell which video is playing in an opted-in sequence.

Follow [Motion and Animation](../../practices/motion-and-animation.md#autoplay) for automatic motion and sound thresholds. For decorative video behind brochure or landing-page content, use the [background video pattern](../../practices/motion-and-animation.md#background-video).

Use native buttons for custom actions. Where the button names the next action, change ‘Play’ to ‘Pause’ or ‘Mute’ to ‘Unmute’ when the media state changes. Keep the text, accessible name and icon in sync. A stable label with `aria-pressed` can suit an on/off control such as ‘Captions’.

Derive controls from the actual media state, including changes initiated by native or platform controls. Return to ‘Play’ when playback ends. If a play request fails, show the current state and say how to retry or use an alternative. Give timely, perceivable feedback for buffering, unavailable media or other interruptions. Use [persistent inline feedback](../notifications-and-status-messages/guide.md#persistent-inline-feedback) for messages people need to read or act on.

Keep controls visible while they contain keyboard focus. Make them easy to reveal with the supported inputs if they fade during playback. Let people interrupt an action and move out of the player with the usual navigation commands.

### Seek through the video

Provide a labelled native range input for a custom seek control. Let people move it with keyboard commands, touch and pointer. Show the current position and duration, and keep the visible position, range value and accessible time in sync during playback and after a seek.

For a recording, use seconds for `min`, `max` and `value`, and set the maximum from the duration when it becomes known. Use `aria-valuetext` for a readable value such as ‘15 seconds of 1 minute 35 seconds’. Let the native input expose the numeric values. Keep routine playback updates out of live regions.

For live media, use the actual seekable window if the stream supports seeking. When seeking is unavailable, remove or disable the seek control and explain its availability where that helps people understand the player.

### Audio-only player

Use native `<audio controls>` as the baseline for audio-only recordings or streams. Give each player a meaningful programme or recording name; distinguish multiple players on the same page using their surrounding headings or labelled groups. Where a browser exposes native controls differently, verify the actual names, operation and focus order on supported platforms.

Apply the shared Play/Pause, mute and volume (where supported), seek, buffering, failure and end-of-playback behaviour to audio. Never start audible audio on load, focus, hover or scroll. Audio starts when the person chooses Play; switching focus or returning to the page must not restart a paused recording. If an explicitly opted-in sequence is supported, provide an off setting and cancel pending starts on pause or opt-out. Do not offer a video-only caption, fullscreen or picture-in-picture control for audio-only content.

For a recording, expose elapsed time and duration; for a live stream, identify it as live and offer seeking only within its actual seekable window. Where speed, volume or skip controls are offered, label their purpose and current value and operate them through supported input methods. Reflect actual media state, including platform changes; do not announce every time update.

Provide a clearly labelled transcript link beside prerecorded speech or meaningful sound, with the transcript accessible independently of the player and its scripts. The transcript describes relevant sounds as well as speech. For live audio, identify available live alternatives without promising an unavailable service. If playback fails, keep the transcript or other supplied alternative reachable and provide a clear recovery choice. A transcript is content access, not a playback control, and does not replace synchronised captions where these are required for video.

### Available media access services

Apply video captions, audio description, language tracks, described versions and sign-language versions according to the content and available services. Make their availability and selected state clear before and during playback. Use distinct labels for captions, audio description and transcripts; do not imply that captions provide audio description or that a transcript is synchronised. If a service is provided as a separate destination, label the link and keep it accessible independently of playback. Do not display an inoperative service control. If an offered service fails, explain the failure and identify any available alternative without silently changing the user's preference.

<span id="reference-implementation"></span>

## Build this pattern

[Build Video Controls from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

### Markup example

This baseline uses native playback and text-track controls. Replace the example media and track paths with working assets. Use `kind="captions"` for tracks that include dialogue and relevant sounds. Label each track in the player so people can find the right language. The link outside the player remains available if the browser supports video but cannot load the source.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L72-L81)

Select a fallback that can be used independently, such as an accessible video destination or a download with its matching caption file where appropriate. Provide access to the transcript or described version when supplied.

Keep custom controls hidden until their event handling, state updates and available access services work. Replace the native controls only then. If the enhancement fails, restore native controls and keep alternative access links available. See [Progressive Enhancement](../../practices/progressive-enhancement.md).

### Audio-only markup example

Use the real recording and transcript paths in the host:

```html
<section aria-labelledby="episode-title">
  <h2 id="episode-title">Programme interview</h2>
  <audio controls preload="metadata" aria-labelledby="episode-title">
    <source src="interview.mp3" type="audio/mpeg">
  </audio>
  <p><a href="interview-transcript.html">Read the programme interview transcript</a></p>
</section>
```

Keep the transcript outside the audio element so that it remains reachable even when the source fails. Do not remove native controls until a custom replacement has been verified.

### Timeline markup

This snapshot shows a finite recording 15 seconds into a 95-second duration. It needs script to update the slider and visible time from the media, and to seek when the person moves the slider. Keep these updates in step with confirmed position changes.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Video%20Controls.md#L91-L96)

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Run the checks on the supported browsers, devices and assistive technologies. Use a recording with captions and test audio description and each other access service where supplied.

| Method and action | Expected result |
| --- | --- |
| <span id="video-controls-01"></span> Block scripts and reload. Repeat with an enhancement failure. Simulate an unavailable media source. | Native controls remain usable when media loads. A media error is clear and any supplied alternative stays reachable. Uninitialised controls do not appear. |
| <span id="video-controls-02"></span> Tab into the custom controls, start and pause playback, mute and unmute, then let playback end. Where available, change state using platform controls as well. | Play/Pause comes first and Mute/Unmute comes next where present. The control label, accessible name, icon and playback state agree. The final playback action is Play. Focus remains visible and can leave the player. |
| <span id="video-controls-03"></span> Enable and disable captions and audio description. Check alternate tracks or the described version if provided. | On/off controls for available services are easy to find. The selected state agrees with what is shown or heard. Captions are legible, synchronised and clear of the controls. |
| <span id="video-controls-04"></span> Seek by keyboard, touch and pointer. With a screen reader, check the value before and after seeking, and listen during normal playback. | The video moves to the requested position within the available range. Visible and accessible elapsed time and duration agree. Continuous playback does not create repeated live announcements. |
| <span id="video-controls-05"></span> Wait for controls to fade, then return to the player by keyboard and touch. Enable forced colours and repeat. Check enlarged text and narrow layouts separately. | Controls can be revealed without hover. Focused controls stay visible. Labels, states, slider parts and focus remain distinguishable and targets stay usable. |
| <span id="video-controls-06"></span> With autoplay off, load the page, move the pointer across the video, Tab into its controls and scroll it out of view and back. Then activate Play. | The video stays paused and silent until Play is activated. Playback starts and the control reflects its state. |
| <span id="video-controls-07"></span> If opt-in autoplay is supported, enable it and reload. Pause the video, move focus away and scroll away and back. Turn autoplay off and reload. In a separate run, reload with reduced motion enabled. | Opted-in playback starts muted. A paused video stays paused during navigation within the page. Turning autoplay off or enabling reduced motion prevents automatic starts on load. The Play control remains usable for informational video. |
| <span id="video-controls-08"></span> Let a clip finish with loop and auto-next off. Where those options exist, test them separately. Pause near the end or during any auto-next countdown. Turn auto-next off, navigate to another video and let it finish. | The default is one play-through. Each opted-in mode behaves as labelled. Pausing cancels any pending start. The next item waits for activation after opt-out, and focus remains usable throughout. |
| <span id="video-controls-09"></span> Interrupt playback or seek with buffering, then simulate a playback failure. | Feedback is perceivable, controls reflect the actual state and the available recovery action is clear. |
| <span id="video-controls-27"></span> Load an audio-only recording with scripts blocked and with enhancement failure; follow its transcript link; simulate a source failure. | A named native player remains operable if the source loads; the labelled transcript stays independently reachable and the error and available recovery are clear. |
| <span id="video-controls-28"></span> Load audio with autoplay off; focus, hover and scroll; activate Play, change supported volume or speed controls, pause, move away and return. | Audio is silent until activation, state and available controls agree with actual playback, and paused audio does not restart. |
| <span id="video-controls-29"></span> Seek a recording, then test live streams with and without a seekable window using supported inputs. | Recording position and duration agree; live seeking respects the actual available range, and unavailable seeking is not offered as operative. Routine time changes are not repeatedly announced. |
| <span id="video-controls-30"></span> Navigate between two named players and inspect available audio-only and video access services; change an offered service and simulate its failure. | Players are distinguishable; only applicable services appear; controls expose their actual state, failures are clear, and independent alternatives remain reachable. |

### Supplied QA scripts

- [Toggle Button Test Criteria](../../qa/supplied/toggle-button.md) — Apply only to a stable-label toggle. Use the guide’s own checks for changing Play/Pause or Mute/Unmute action labels.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Video element auditory content has captions (f51b46)](../../qa/w3c-act/f51b46.md)
- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Form field has non-empty accessible name (e086e5)](../../qa/w3c-act/e086e5.md)

<span id="related-references"></span>

## Sources

- [Accessible web video player controls in Inclusive Media Interfaces](https://github.com/Double-FW/Inclusive-Media-Interfaces/blob/main/Accessible_Web_Video_Player_Controls.md)
- [Historical video controls draft](https://github.com/Double-FW/Inclusive-Media-Interfaces/blob/main/Accessible_Video_Controls_Organisation_Agnostic_Draft.md)
- [MDN: Using the ARIA group role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Techniques/Using_the_group_role)
- [What is an accessible name?](https://developer.paciellogroup.com/blog/2017/04/what-is-an-accessible-name/)
- [IE focus bugs with focusable elements](https://simplyaccessible.com/article/7-solutions-svgs/#acc-heading-4)
- [Styling Cross-browser compatible range inputs](https://css-tricks.com/styling-cross-browser-compatible-range-inputs-css/)
- [CSS flex shorthand](https://css-tricks.com/almanac/properties/f/flex/)
- [Autoplay Policy Changes](https://developers.google.com/web/updates/2017/09/autoplay-policy-changes)
- [Accessible Interactive Media Control](https://github.com/Double-FW/Inclusive-Media-Interfaces/blob/main/Accessible_Interactive_Media_Control.md)
- [caption and subtitle guidance](https://github.com/Double-FW/Closed-Caption-Subtitles/blob/main/Closed_Caption_Subtitle_Guidelines.md)
- [Video element auditory content has captions (f51b46)](https://www.w3.org/WAI/standards-guidelines/act/rules/f51b46/proposed/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Form field has non-empty accessible name (e086e5)](https://www.w3.org/WAI/standards-guidelines/act/rules/e086e5/proposed/)
