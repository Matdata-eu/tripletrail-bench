#!/bin/bash
# TripleTrail with the settings of TT_TUNE_A (tripletrail#347): see tripletrail-tune.sh.
exec "$(dirname "$0")/tripletrail-tune.sh" a "$@"
