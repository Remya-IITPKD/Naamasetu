#!/bin/bash
# Limited training data: N Naamapadam sentences, with and without training on Naamasetu first.
#   sbatch --export=ALL,TGT_LANG=mr,MODEL=mbert,N=500 slurm/low_data.slurm
#   MODEL : mbert | xlmr      N : 500 | 1000      (three seeds in one job)
# Naamapadam only : pretrained encoder -> N Naamapadam sentences
# Augmented       : pretrained encoder -> Naamasetu -> the same N Naamapadam sentences
# Batch size 16 and learning rate 3e-5 for the N sentences. The 500 sentences are the first half of the 1,000.
# The exact subsets of the paper are not in this repository. This script draws a new random sample
# (seed 13), so its scores will differ slightly from the reported ones.
#SBATCH --job-name=naamasetu-lowdata
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=24:00:00
#SBATCH --output=logs/%x_%j.out
#SBATCH --error=logs/%x_%j.err

set -euo pipefail
: "${TGT_LANG:?}" "${MODEL:?}" "${N:?}"
PYTHON=${PYTHON:-python}
SEEDS=${SEEDS:-"42 43 44"}
cd "${SLURM_SUBMIT_DIR:-.}"
L=$TGT_LANG; GOLD=data/naamapadam/$L; OUT=runs/low_data/$MODEL/$L/n$N; mkdir -p logs "$OUT"

case "$MODEL" in
  mbert) BASE=${MODEL_PATH:-bert-base-multilingual-cased}; START_LRS=${START_LRS:-"5e-6 1e-5 3e-5 5e-5"} ;;
  xlmr)  BASE=${MODEL_PATH:-xlm-roberta-base};             START_LRS=${START_LRS:-"3e-5"} ;;
  *) echo "unknown MODEL=$MODEL"; exit 1 ;;
esac

# N random Naamapadam sentences (the same for every seed and both settings)
SUB=$OUT/train.jsonl
$PYTHON - "$GOLD/train.jsonl" "$N" "$SUB" <<'PY'
import random, sys
src, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
rows = [l for l in open(src, encoding="utf-8") if l.strip()]
picked = random.Random(13).sample(rows, min(1000, len(rows)))[:n]
open(out, "w", encoding="utf-8").writelines(l.rstrip("\n") + "\n" for l in picked)
PY

# Naamasetu sentences: rebuilt files for Assamese and Marathi, released files for the others
START=runs/low_data/$MODEL/$L/naamasetu_only; SILVER=$START/train.jsonl; mkdir -p "$START"
if [ -f "data/revision/$L/silver_train_$L.jsonl.gz" ]; then
  gunzip -c "data/revision/$L/silver_train_$L.jsonl.gz" > "$SILVER"
else
  $PYTHON scripts/09_silver_only_split.py --lang "$L" --out-dir "$START"
  mv "$START/silver_train_$L.jsonl" "$SILVER"
fi

run() {  # start model, training file, output directory, learning rates, seed
  $PYTHON scripts/05_train_ner.py --lang "$L" --model-path "$1" --train "$2" --dev "$GOLD/dev.jsonl" \
      --test "$GOLD/test.jsonl" --lrs $4 --batch-size 16 --seed "$5" --output-dir "$3"
}
best() {  # model with the highest dev F1
  $PYTHON -c 'import json, sys; print("%s/bs16_lr%g/final_model" % (sys.argv[1], json.load(open(sys.argv[1] + "/results.json"))["best_lr"]))' "$1"
}

# one Naamasetu model (seed 42) is the starting point for all seeds and both values of N
[ -f "$START/results.json" ] || run "$BASE" "$SILVER" "$START" "$START_LRS" 42
INIT=$(best "$START")

for SEED in $SEEDS; do
  for SETTING in naamapadam_only augmented; do
    if [ "$SETTING" = augmented ]; then FROM=$INIT; else FROM=$BASE; fi
    DIR=$OUT/${SETTING}_seed$SEED
    run "$FROM" "$SUB" "$DIR" 3e-5 "$SEED"
    # word-level F1 = type_f1 in this file
    $PYTHON scripts/06_evaluate.py --model "$(best "$DIR")" --data "$GOLD/test.jsonl" \
        --out "$DIR/eval_test.json" --save-predictions
  done
done
