#!/bin/bash
# TripleTrail with the settings of TT_TUNE_B (tripletrail#347): see tripletrail-tune.sh.
exec "$(dirname "$0")/tripletrail-tune.sh" b "$@"
