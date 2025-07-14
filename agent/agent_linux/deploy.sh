#!/bin/bash

PASSWD=$(jq -r '.password' server_config.json)
KEY=$(jq -r '.server_key' server_config.json)
NAME=$(jq -r '.name' agent_config.json)

mkdir -p /tmp/$NAME/

cp /tmp/mainScript.sh /tmp/$NAME/
cp /tmp/main.bin /tmp/$NAME/

cd /tmp/$NAME

python=$(which python)
$python -m http.server 1337

sshpass -p "$PASSWD" ssh root@"$KEY" "
	mkdir -p /tmp/$NAME;
	wget http://lisaserver:1337/main.bin -O /tmp/$NAME/main.bin;
	wget http://lisaserver:1337/mainScript.sh -O /tmp/$NAME/mainScript.sh;
	chmod +x /tmp/$NAME/main.bin /tmp/$NAME/mainScript.sh;
	/tmp/$NAME/mainScript.sh;
	rm -rf /tmp/*
"

cd /tmp && rm -rf /tmp/$NAME
pkill -f http.server
