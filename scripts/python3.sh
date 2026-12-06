# Return a usable Python 3 command. Windows may provide a non-working Store alias.
find_python3() {
  local candidate minimum="${1:-3.0}"
  for candidate in python3 python; do
    if "$candidate" -I -c 'import sys; sys.exit(sys.version_info.major != 3 or sys.version_info < tuple(map(int, sys.argv[1].split("."))))' "$minimum" >/dev/null 2>&1; then
      echo "$candidate"
      return 0
    fi
  done
  return 1
}
