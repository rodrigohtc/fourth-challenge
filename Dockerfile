# Usar uma imagem leve do Python com suporte ao Tensorflow
FROM python:3.12-slim

# Definir diretório de trabalho
WORKDIR /workspace

# Copiar os requerimentos e instalar
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar a pasta da aplicação
COPY ./app ./app

# Expor a porta que o FastAPI roda
EXPOSE 8000

# Comando para iniciar a API utilizando o Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]