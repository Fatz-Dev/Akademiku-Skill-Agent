#!/usr/bin/env bash
set -euo pipefail

TARGET="antigravity"
SCOPE="project"
PROJECT_PATH="$(pwd)"
SKILL_NAME="ai-research-workflow"
CUSTOM_DEST=""
FORCE="false"
INSTALL_DEPS="false"

usage() {
  cat <<'EOF'
Pemakaian: ./install.sh [OPSI]

Memasang paket Mother Skill ai-research-workflow secara utuh ke direktori skill agen AI Anda.

Opsi:
  --target <agen>        antigravity | claude | codex | opencode | cursor | gemini | windsurf | copilot | agents (default: antigravity)
  --scope <cakupan>      project | global (default: project)
  --project-path <dir>   Direktori proyek tujuan untuk instalasi project-scoped (default: direktori aktif)
  --name <nama-skill>    Nama folder terpasang (default: ai-research-workflow)
  --dest <path>          Direktori tujuan kustom (menimpa --target dan --scope)
  --force                Timpa direktori instalasi yang sudah ada
  --install-deps         Jalankan 'python3 -m pip install -r requirements.txt' setelah menyalin
  -h, --help             Tampilkan bantuan ini
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="${2:-}"; shift 2 ;;
    --scope) SCOPE="${2:-}"; shift 2 ;;
    --project-path) PROJECT_PATH="${2:-}"; shift 2 ;;
    --name) SKILL_NAME="${2:-}"; shift 2 ;;
    --dest) CUSTOM_DEST="${2:-}"; shift 2 ;;
    --force) FORCE="true"; shift ;;
    --install-deps) INSTALL_DEPS="true"; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Argumen tidak dikenal: $1" >&2; usage; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ ! -f "$SCRIPT_DIR/SKILL.md" ]]; then
  echo "Galat: berkas root SKILL.md tidak ditemukan di '$SCRIPT_DIR'." >&2
  exit 1
fi

if [[ -n "$CUSTOM_DEST" ]]; then
  DEST="$CUSTOM_DEST"
else
  case "$TARGET:$SCOPE" in
    antigravity:global) DEST="$HOME/.gemini/config/skills/$SKILL_NAME" ;;
    antigravity:project) DEST="$PROJECT_PATH/.agents/skills/$SKILL_NAME" ;;
    claude:global) DEST="$HOME/.claude/skills/$SKILL_NAME" ;;
    claude:project) DEST="$PROJECT_PATH/.claude/skills/$SKILL_NAME" ;;
    codex:global|opencode:global|agents:global) DEST="$HOME/.agents/skills/$SKILL_NAME" ;;
    codex:project|opencode:project|agents:project) DEST="$PROJECT_PATH/.agents/skills/$SKILL_NAME" ;;
    cursor:global) DEST="$HOME/.cursor/skills/$SKILL_NAME" ;;
    cursor:project) DEST="$PROJECT_PATH/.cursor/skills/$SKILL_NAME" ;;
    gemini:global) DEST="$HOME/.gemini/skills/$SKILL_NAME" ;;
    gemini:project) DEST="$PROJECT_PATH/.gemini/skills/$SKILL_NAME" ;;
    windsurf:global) DEST="$HOME/.codeium/windsurf/skills/$SKILL_NAME" ;;
    windsurf:project) DEST="$PROJECT_PATH/.windsurf/skills/$SKILL_NAME" ;;
    copilot:global) DEST="$HOME/.copilot/skills/$SKILL_NAME" ;;
    copilot:project) DEST="$PROJECT_PATH/.github/skills/$SKILL_NAME" ;;
    *)
      echo "Galat: --target '$TARGET' atau --scope '$SCOPE' tidak valid." >&2
      exit 1
      ;;
  esac
fi

echo "Memasang '$SKILL_NAME' untuk agen '$TARGET' (cakupan $SCOPE)..."
echo "  Sumber: $SCRIPT_DIR"
echo "  Tujuan: $DEST"

if [[ -e "$DEST" ]]; then
  if [[ "$FORCE" != "true" ]]; then
    echo "Galat: direktori tujuan sudah ada ('$DEST'). Jalankan ulang dengan --force untuk menimpa." >&2
    exit 1
  fi
  rm -rf "$DEST"
fi

mkdir -p "$DEST"

tar -C "$SCRIPT_DIR" \
  --exclude='.git' \
  --exclude='__pycache__' \
  --exclude='.venv' \
  --exclude='venv' \
  --exclude='.pytest_cache' \
  --exclude='tmp_outputs' \
  --exclude='*.pyc' \
  --exclude='*.pyo' \
  --exclude='.DS_Store' \
  -cf - . | tar -C "$DEST" -xf -

for rel in \
  "SKILL.md" \
  "00-ai-research-orchestrator/SKILL.md" \
  "01-research-discovery/SKILL.md" \
  "02-research-feasibility/SKILL.md" \
  "03-literature-review/SKILL.md" \
  "04-research-planning/SKILL.md" \
  "05-research-execution/SKILL.md" \
  "06-data-analysis/SKILL.md" \
  "07-academic-writing/SKILL.md" \
  "08-quality-control-publication/SKILL.md" \
  "_shared/scripts/verify_citations.py" \
  "_shared/scripts/imrad_qc_check.py" \
  "_integrated_skills"
do
  if [[ ! -e "$DEST/$rel" ]]; then
    echo "Verifikasi gagal: '$rel' tidak ditemukan di '$DEST'." >&2
    exit 1
  fi
done

echo "Instalasi selesai! Seluruh folder wajib dan skrip terverifikasi."

if [[ "$INSTALL_DEPS" == "true" && -f "$DEST/requirements.txt" ]]; then
  echo "Memasang dependensi Python..."
  python3 -m pip install -r "$DEST/requirements.txt"
fi

echo ""
echo "Langkah berikutnya:"
echo "  1. Panggil '/ai-research-workflow' di agen Anda atau arahkan ke:"
echo "     $DEST/SKILL.md"
echo "  2. Dependensi Python opsional untuk _shared/scripts/:"
echo "     python3 -m pip install -r \"$DEST/requirements.txt\""
