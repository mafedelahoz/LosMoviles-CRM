@echo off
echo ================================================================================
echo Probando endpoint del backend
echo ================================================================================
curl http://localhost:5000/api/clientes/tipo/cliente > temp_response.json
echo.
echo ================================================================================
echo Respuesta guardada en temp_response.json
echo ================================================================================
python -c "import json; data=json.load(open('temp_response.json')); print(f'\nTotal: {len(data)}'); [print(f'{c[\"id\"]}: {c[\"nombre\"]}') for c in data]"
pause
