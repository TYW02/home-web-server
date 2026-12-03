#!/bin/bash
set -euo pipefail
PI="zero@192.168.1.14"
ssh "$PI" 'rm -rf /tmp/lecture-deploy'
scp -rq ./site "$PI:/tmp/lecture-deploy"
ssh "$PI" '~/deploy-lecture.sh'