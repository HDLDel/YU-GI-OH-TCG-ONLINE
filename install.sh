#!/bin/sh

DESTINATION_DIR=${XDG_DATA_HOME:-~/.local/share}/applications
IN_FILE=config/io.github.edo9300.EDOPro.desktop.in
OUT_NAME=io.github.edo9300.EDOPro.desktop

cd $(dirname $0) &&
sed "s|{INSTALL_PATH}|$PWD|" $IN_FILE > $DESTINATION_DIR/$OUT_NAME &&
chmod +x $DESTINATION_DIR/$OUT_NAME
