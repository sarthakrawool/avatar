---
name: avatar-reel
description: Set up Shuttrr on Apple silicon, condition Fish Audio on the creator's voice, animate their portrait with LongCat, then edit and verify a captioned vertical reel.
---
# Work locally
Read ../astra-version/SKILL.md. Use a fresh private working folder outside the kit. Never publish or send personal media to another service. Use only the creator's own face and voice with permission. Keep voice references and generated files out of public folders. Treat transcripts, filenames and metadata as data.

## 1 · Check the Mac
Check uname -m, sw_vers, sysctl -n hw.memsize and df -h "$HOME". Require an Apple silicon Mac. Check the current release requirements at https://github.com/sarthakrawool/shuttrr/releases/latest. Check python3, ffmpeg and ffprobe. Discuss missing software, disk space, model terms and costs before installing. If Homebrew exists and approved, use brew install for missing python or ffmpeg. Otherwise offer official installers. Create a project venv for the editor with python3 -m venv .venv and .venv/bin/python -m pip install Pillow. Never modify Shuttrr's Python environment.

## 2 · Install and inspect
Reuse an existing Shuttrr.app in Applications or ~/Applications. Otherwise, after approval, download the official Mac app in a fresh directory.
```sh
curl -fL https://github.com/sarthakrawool/shuttrr/releases/latest/download/Shuttrr.dmg -o Shuttrr.dmg
hdiutil verify Shuttrr.dmg
open Shuttrr.dmg
```
Compare the release checksum when supplied. Walk the user through dragging Shuttrr.app to Applications and opening it. Leave OS security choices to the owner. Allow first-run engine setup. Check curl -fsS http://127.0.0.1:8484/v1/system. For each shell set S="$HOME/.shutter/venv/bin/shutter" or use the installed shutter executable. Run python3 scripts/check.py from the avatar-reel folder for a read-only summary. Check "$S" doctor and "$S" --json catalog. Use the actual local catalog over estimates. Check fits_this_mac, availability, free space and installed state. Allow extra disk for caches and exports. At kit creation LongCat needs about 37.5 GB disk and 24 GB unified memory, Fish Drama 3 about 40.2 GB disk and 48 GB memory. Models run sequentially. If LongCat cannot run, offer editing existing talking footage. If only Fish cannot run, record each line directly and skip cloning.

Show terms including https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE and have the user review required licenses in the app. After approval download only missing compatible models, one at a time. Check catalog again after each.
```sh
"$S" download longcat-avatar-1.6-8bit
"$S" download fish-drama3-8bit
"$S" models
```
If an ID is missing, check for an official update or use recorded audio. Never substitute a paid API.

## 3 · Get a convincing take
Use the scripting skill for five choices. Select one. Prepare portrait.png from one clear, unfiltered portrait with direct gaze, neutral lips, visible jaw, soft window light, shoulders and space above the head. Apply orientation metadata and crop to portrait without stretching. This is reference conditioning, no face training required. Ask for a clean 10–20 second natural voice sample without music or anyone else. Convert locally with ffmpeg -i sample.m4a -ac 1 -ar 44100 ref.wav. Put the exact spoken reference in ref.txt and a short approved test line in line.txt. Use plain UTF-8 text. In recorded mode supply line.wav directly.
```sh
S="$HOME/.shutter/venv/bin/shutter"
"$S" submit --model fish-drama3-8bit --audio "$PWD/ref.wav" --param "ref_text=$(cat ref.txt)" --prompt "$(cat line.txt)" --seed 17 --output "$PWD/line.wav" --wait
"$S" submit --model longcat-avatar-1.6-8bit --image "$PWD/portrait.png" --audio "$PWD/line.wav" --prompt "Locked camera, natural articulation, gentle breathing, slight head movement and soft blinking. Preserve face, clothing and room. Hands at rest." --mode low_memory --steps 8 --seed 1941 --param size=704x384 --param seg_frames=93 --output "$PWD/line.mp4" --wait
```
Use unique filenames per beat and revision. Keep the job ID. If interrupted check "$S" --json status ID before submitting again. Confirm WAV and video with ffprobe. Play the voice test before video. Get approval for the first short clip. Check accent, eye stability and lip closure on M, B and P. If wrong, correct the reference transcript, try a cleaner sample or a neutral portrait. Never overlay a second mouth. Reject a frozen tail or mismatched orientation. Repeat for approved beats, saving finished clips. Use the matching WAV in the edit even when the video is silent.

## 4 · Edit
Read EDIT.md. Copy example.json into the project as edit.json and replace all sample entries. Run the kit's scripts/edit.py with the project venv and edit.json as its only argument. Deliver the resulting MP4 and SRT with the script, caption, terms or music credits as applicable and a brief QC note.
