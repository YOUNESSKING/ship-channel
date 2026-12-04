#!/usr/bin/env bash
# Fleet's End v6: everything a fresh cloud session needs to build a video in the locked style (STYLE_LOCK_V6.md).
# Idempotent: every step is skipped when its result already exists. Run from anywhere: bash tools/setup_v6.sh
# What is NOT done here (needs a connector, see FLEETS_END_V6_BRIEF.md): the Epidemic Sound SFX kit (licensed, never in git).
set -u
R="$(cd "$(dirname "$0")/.." && pwd)"; cd "$R"
ok() { echo "  ok  $*"; }; step() { echo "== $*"; }

step "python packages (voice, timing, mixing, QA)"
if python3 -c "import kokoro_onnx, faster_whisper, pyloudnorm, soundfile, scipy, PIL" 2>/dev/null; then ok present; else pip install -q kokoro-onnx faster-whisper pyloudnorm soundfile scipy pillow numpy && ok installed; fi

step "Kokoro voice model (tts/, git-ignored)"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "tts/$f" ] && ok "$f" || { curl -sSL --retry 4 -o "tts/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f" && ok "$f downloaded"; }
done
[ -s tts/voices/archive_style.npy ] && ok "Archive voice style (in git)"

step "Lemo-Opuscar renderer (scene library, frame-exact map pre-render)"
L=/home/user/lemomo-ai/lemo-opuscar
[ -d "$L/.git" ] || { mkdir -p /home/user/lemomo-ai && git clone -q https://github.com/lemomo-ai/lemo-opuscar "$L"; }
[ -d "$L/node_modules/three" ] || (cd "$L" && npm install --silent >/dev/null 2>&1)
[ -e ~/lemo-opuscar ] || ln -s "$L" ~/lemo-opuscar
[ -d "$L/node_modules/three" ] && ok "lemo-opuscar + node_modules" || echo "  !! lemo-opuscar npm install failed"

step "earshot (listening QA)"
E=/home/user/leonxlnx
[ -d "$E/earshot/.git" ] || { mkdir -p "$E" && git clone -q https://github.com/Leonxlnx/earshot "$E/earshot"; }
[ -x "$E/venv/bin/python3" ] || python3 -m venv "$E/venv"
"$E/venv/bin/python3" -c "import earshot" 2>/dev/null || "$E/venv/bin/pip" install -q -e "$E/earshot[listen]" || "$E/venv/bin/pip" install -q -e "$E/earshot"
[ -e /usr/local/bin/earshot ] || ln -s "$E/venv/bin/earshot" /usr/local/bin/earshot 2>/dev/null || true
command -v earshot >/dev/null && ok earshot || echo "  !! earshot not on PATH"

step "skills (vendored in .claude/skills: earshot, real-sound, lemo-opuscar, hyperframes, hyperframes-cli, hyperframes-registry, media-use, video-thumbnail, watch)"
mkdir -p ~/.claude/skills
for s in earshot real-sound lemo-opuscar hyperframes hyperframes-cli hyperframes-registry media-use video-thumbnail watch; do [ -d ".claude/skills/$s" ] && [ ! -e ~/.claude/skills/$s ] && cp -r ".claude/skills/$s" ~/.claude/skills/; done
ok "skills copied to ~/.claude/skills"

step "HyperFrames CLI (chapter renders)"
npx -y hyperframes@0.8.188 --version >/dev/null 2>&1 && ok "hyperframes 0.8.188" || echo "  !! npx hyperframes@0.8.188 failed"

step "assets in git (CC0 / CC BY, credited)"
ls assets/sfx/openverse/*.wav >/dev/null 2>&1 && ok "Openverse SFX: $(ls assets/sfx/openverse/*.wav | wc -l) files (assets/sfx/OPENVERSE_SFX.md)"
ls assets/music/candidates/zabriskie/*.m4a >/dev/null 2>&1 && ok "Zabriskie Neptune Flux music (CC BY 4.0)"

step "Epidemic SFX kit (licensed, git-ignored)"
n=$(ls assets/sfx/epidemic/*.wav 2>/dev/null | wc -l)
if [ "$n" -ge 20 ]; then ok "$n files"; else echo "  !! only $n files: re-download with the Epidemic Sound connector, IDs in assets/sfx/EPIDEMIC_SFX.md (md5 lock: tools/sound/epidemic_md5.json)"; fi

step "check"
python3 tools/sound/check_sound_lock.py >/dev/null 2>&1 && ok "static sound lock" || echo "  !! sound lock fails (usually: Epidemic files missing)"
echo "done"
