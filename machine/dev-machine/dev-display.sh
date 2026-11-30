# Lets agents in SSH or terminal shells drive the remote desktop. Reads the live desktop session.
# Source it from the shell profile (see ../shell-profile-snippet.sh). Change xfce4-session if your desktop differs.
_p=$(pgrep -u "$(id -u)" -x xfce4-session | head -1)
if [ -n "$_p" ]; then
  export $(tr '\0' '\n' < /proc/$_p/environ | grep -E '^(DISPLAY|XAUTHORITY|DBUS_SESSION_BUS_ADDRESS)=' | xargs)
fi
unset _p
