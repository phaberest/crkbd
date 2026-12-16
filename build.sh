#!/bin/sh
set -e
userspace=$(cd "$(dirname "$0")" && pwd)
cd "${QMK_FIRMWARE:-$userspace/../qmk_firmware}"
QMK_USERSPACE="$userspace" SKIP_FLASHING_SUPPORT=1 \
    util/docker_build.sh holykeebs/corne:phaberest -j8 "$@"
