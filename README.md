# Avatar

Make a vertical talking-head reel from a photo, your voice and an idea. This kit gives a local coding agent two skills and a video editor. Shuttrr runs the video and speech models on your Mac.

## Start with one prompt

Open a coding agent that can run Terminal commands on your Mac, such as Codex or Claude Code. Paste this into a new chat. Your agent will fetch the files for you.

```text
Help me make one vertical reel on my Mac. Fetch https://github.com/sarthakrawool/avatar with git clone into a new folder, or reuse my existing checkout without overwriting my work. Read README.md, avatar-reel/SKILL.md and astra-version/SKILL.md. Inspect the scripts before running them. Check my Mac and show download sizes before asking me to approve installs. Set up Shuttrr and help me write five original scripts. Let me pick one. Use only my own portrait and voice, keep media local, and offer recorded narration if voice cloning doesn't fit. Show me a short test before rendering the full reel. Edit with captions, tight cuts and subtle zooms. Verify the MP4 and SRT. Do not publish anything.
```

[Copy the prompt on my website](https://sarthakrawool.com/avatarSetup/) or [read it as plain text](COPY-PROMPT.txt).

## What you need

- An Apple silicon Mac with Git. If Git is missing, use Apple's Command Line Tools. The agent can guide you through installing Python 3, Pillow and FFmpeg.
- One front-facing portrait, a 10–20 second recording of your normal speaking voice and an exact transcript. Use only your own likeness. Keep these in a separate, private project folder.
- A business or topic, one viewer question and something you can show to prove your answer.

| Workflow | Unified memory to plan for | Approximate model storage |
| --- | ---: | ---: |
| Edit existing footage | No model required | None |
| LongCat with recorded narration | 24 GB | 37.5 GB |
| LongCat and Fish Drama 3 voice cloning | 48 GB | 77.7 GB total |

Check the current [Shuttrr](https://github.com/sarthakrawool/shuttrr) catalog first. Allow extra space for caches and exports. The app and models download separately. Review [Fish Audio's terms](https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE) and your agent’s privacy and billing settings. Local inference does not change what your coding agent shares with its provider.

## Inside

1. [Scripting](astra-version/SKILL.md) turns a viewer problem into five script options and a shot list.
2. [Avatar production](avatar-reel/SKILL.md) checks your Mac, sets up the app and models, tests your voice and animates the portrait. No face training is needed.
3. [Editing](avatar-reel/EDIT.md) covers dialogue cuts, caption timing, camera moves and export checks. The included Python editor uses an [edit list](avatar-reel/example.json) to export a captioned 1080 × 1920 MP4 and SRT.

## Manual setup

```sh
git clone https://github.com/sarthakrawool/avatar.git
cd avatar
python3 avatar-reel/scripts/check.py
```

The check is read-only. If it reports a missing engine, follow the [install guide](avatar-reel/SKILL.md) and run it again after first launch. If Fish won't fit, record the final narration yourself. For an existing shoot, skip the models and go straight to the editor. Keep your project outside this checkout. Review and label generated media appropriately before sharing.
