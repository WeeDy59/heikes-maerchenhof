export PATH=/tmp/claude-0/s/238908589760/scratchpad/dotnet:$PATH DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1; cd /tmp/claude-0/s/238908589760/scratchpad/sim
[ -n "$NB" ] || timeout 110 dotnet build -c Release -v q 2>&1 | grep -E "error" | sed 's# \[/tmp.*##' | sort -u | head -40
timeout ${T:-100} dotnet bin/Release/net8.0/sim.dll "$@"
