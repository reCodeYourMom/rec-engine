@echo off
REM infra\start-all.bat

echo 🚀 Démarrage de REC.AI (Windows)…
docker-compose up --build -d
echo ✅ Services lancés. Pour voir les logs : make infra-logs
pause
