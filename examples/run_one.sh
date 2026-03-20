# Build one sample in dataset

OPENSWE_ROOT="/Users/cuipengcheng/WorkSpace/OpenSWE"
DATA_PATH="/Users/cuipengcheng/WorkSpace/OpenSWE/dataset"
OUTPUT_DIR="/Users/cuipengcheng/WorkSpace/OpenSWE/logs"
SETUP_DIR="/Users/cuipengcheng/WorkSpace/OpenSWE/repocache"
RESULT_DIR="/Users/cuipengcheng/WorkSpace/OpenSWE/results"

DATA_PATH="/Users/cuipengcheng/WorkSpace/OpenSWE/examples/data.example.jsonl"
SELECTED_SAMPLE_ID="anomalyco--opencode-16389-3"

ROUND_LIMIT=4

export PYTHONPATH=$OPENSWE_ROOT:$PYTHONPATH
export OPENAI_KEY="mf-swe"
export OPENAI_API_BASE_URL="https://ai.bizease.uk:8009/v1/"
export CUSTOM_OPENAI_MODEL_NAME="gpt-5.4"
export DOCKER_REPOSITORY="registry.hub.docker.com/example/repo"

python3 -u $OPENSWE_ROOT/app/main.py swe-bench \
  --model custom-openai-model \
  --tasks-map $DATA_PATH \
  --task $SELECTED_SAMPLE_ID \
  --conv-round-limit $ROUND_LIMIT \
  --output-dir $OUTPUT_DIR \
  --setup-dir $SETUP_DIR \
  --results-path $RESULT_DIR
