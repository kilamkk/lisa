#!/bin/bash

BIN="/home/artemii/LinuxAgent/agent/agent_linux/main.bin"
CONFIG="/home/artemii/LinuxAgent/agent/agent_linux/agent_config.json"
USER_ROOT="artemii"
createUser() {
	local name="$1"
	if id -u "$name" &>/dev/null
	then
	       	sudo userdel -f -r "$name" &>/dev/null
<<<<<<< HEAD
	fi
	sudo useradd -s /usr/sbin/nologin "$name"
	sudo usermod -aG audio,video,plugdev "$name"
	
=======
		sudo sed -i "/^DenyUsers.*\b$name\b/d" /etc/ssh/sshd_config
        	sudo sed -i "/^-:$name:ALL/d" /etc/security/access.conf
	fi
	sudo useradd -m -s /bin/bash "$name"
	sudo usermod -aG audio,video,plugdev "$name"
	echo "DenyUsers $name" | sudo tee -a /etc/ssh/sshd_config >/dev/null
    	echo "-:$name:ALL" | sudo tee -a /etc/security/access.conf >/dev/null
    	sudo systemctl reload sshd
>>>>>>> 3d2b74e (Ubuntu work with firefox, no tg)
	echo "$name"
}
gnome_injection() {
	local name="$1"
	local binary_path="$2"
	local uid=$(id -u "$USER_ROOT")
	xhost +SI:localuser:"$name" >/dev/null 2>&1
	local command="sudo -u '$name' '$binary_path'"

	sudo -u "$USER_ROOT" DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$uid/bus" \
		DISPLAY=:0 \
		gnome-terminal -- bash -c "$command; exec bash"
	}

tempdir=$(mktemp -d)
chmod 755 "$tempdir"

cp "$BIN" "$tempdir/main.bin"
cp "$CONFIG" "$tempdir/agent_config.json"

chmod 755 "$tempdir/main.bin"
tempbin="$tempdir/main.bin"


namae=$(createUser "test")

<<<<<<< HEAD
sudo setfacl -m u:"$namae":rx /snap/firefox/current/usr/lib/firefox/firefox
sudo setfacl -m u:"$namae":rx /snap/firefox/current/usr/lib/firefox/geckodriver

=======
#sudo setfacl -m u:"$namae":rx /snap/firefox/current/usr/lib/firefox/firefox
#sudo setfacl -m u:"$namae":rx /snap/firefox/current/usr/lib/firefox/geckodriver
#sudo setfacl -m u:"$namae":rx /snap/bin/telegram-desktop
>>>>>>> 3d2b74e (Ubuntu work with firefox, no tg)

chmod +x "$tempbin"

gnome_injection "$namae" "$tempbin"
