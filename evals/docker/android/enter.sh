# Java takes the home folder from the password file, which has no entry for the operator's user ID.
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Duser.home=$HOME"
exec "$@"
