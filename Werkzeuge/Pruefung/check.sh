export PATH=/tmp/claude-0/s/238908589760/scratchpad/dotnet:$PATH DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
for d in game gamert; do cd /tmp/claude-0/s/238908589760/scratchpad/cc/$d; echo "== $d"; dotnet build -v q 2>&1 | grep -E "error|warning" | sed 's#.*/Scripts/##; s# \[/tmp.*##' | sort -u | head -${1:-40}; done
