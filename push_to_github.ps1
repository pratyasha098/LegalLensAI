$env:Path = "C:\Users\Samyak\AppData\Local\Programs\MinGit\cmd;C:\Users\Samyak\AppData\Local\Programs\MinGit\mingw64\bin;$env:Path"
Write-Host "=== Pushing LegalLens AI to GitHub ===" -ForegroundColor Gold
Write-Host "Remote: https://github.com/pratyasha098/LegalLensAI.git" -ForegroundColor Cyan
git push -u origin main
