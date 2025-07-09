#!/bin/bash

BIN="/home/vboxuser/LinuxAgent/agent/agent_linux/main.bin"
CONFIG="/home/vboxuser/LinuxAgent/agent/agent_linux/agent_config.json"
USER_ROOT="vboxuser"
createUser() {
	local name="$1"
	if id -u "$name" &>/dev/null
	then
		userdel -f -r "$name" &>/dev/null
	fi
	useradd -M -s /usr/sbin/nologin "$name"
        echo "$name"
}
gnome_injection() {
	local name="$1"
	local binary_path="$2"
	local uid=$(id -u "$USER_ROOT")
	local script_path
	local command="sudo -u '$name' '$binary_path'"

	sudo -u "$USER_ROOT" DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$uid/bus" \
		DISPLAY=:0 \
		gnome-terminal -- bash -c "$command; exec bash"
	}

tempdir=$(mktemp -d)
chmod 755 "$tempdir"

cp "$BIN" "$tempdir/main.bin"
cp "$CONFIG" "$tempdir/agent_config.json"
tree -r "$tempdir"
chmod 755 "$tempdir/main.bin"
tempbin="$tempdir/main.bin"


namae=$(createUser "test")

chmod +x "$tempbin"

gnome_injection "$namae" "$tempbin"
