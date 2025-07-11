$FLAGS = @(
    "--onefile",
    "--include-data-files=agent_config.json=agent_config.json"
)

python -m nuitka @FLAGS $args[0]

if ($LASTEXITCODE -eq 0) {
    Write-Output "Compiled!"
}
else {
    Write-Output "Error!"
}