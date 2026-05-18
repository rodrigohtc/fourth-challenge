# API de Previsão de Ações - LSTM (Tech Challenge Fase 4)

Esta é uma aplicação desenvolvida em **FastAPI** que utiliza um modelo preditivo de Deep Learning (Redes Neurais Long Short-Term Memory - **LSTM**) para prever o próximo preço de fechamento de uma ação, com base no histórico de preços.

O modelo (`lstm_model.keras`) foi treinado com dados de séries temporais financeiras. A API recebe uma janela de 60 preços passados, normaliza os dados com um `scaler` (`model_scaler.pkl`) pré-treinado, realiza a predição através do modelo carregado e retorna o valor desnormalizado do próximo preço previsto. Além disso, a aplicação foi instrumentada utilizando o **Prometheus** para coleta de métricas de uso e desempenho da API.

## Tecnologias Utilizadas
- **Python 3.12**
- **FastAPI** (Servidor web de alta performance)
- **Uvicorn** (Servidor ASGI para rodar a aplicação)
- **TensorFlow / Keras** (Para inferência no modelo LSTM)
- **Scikit-Learn (Pickle)** (Para transformação e padronização dos dados com o Scaler)
- **Prometheus FastAPI Instrumentator** (Métricas de observabilidade)
- **Docker** (Para conteinerização do projeto)

---

## Como Executar a Aplicação

### 1. Usando Docker (Recomendado)

A forma mais simples de rodar a API é utilizando o Docker. Com o Docker instalado na sua máquina, siga os passos abaixo na raiz do projeto:

**Construir a imagem da API:**
```bash
docker build -t minha-api-lstm .
```

**Rodar o contêiner:**
```bash
docker run -p 8000:8000 minha-api-lstm
```

A API estará disponível e rodando em: `http://localhost:8000`.

---

### 2. Rodando Localmente com Python

Se preferir rodar a aplicação diretamente na sua máquina, siga os passos:

1. **Crie um ambiente virtual e o ative:**
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows
```

2. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

3. **Inicie a aplicação com Uvicorn:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

---

## Como Utilizar a API

Após iniciar o servidor (em `http://localhost:8000`), você pode acessar a documentação interativa gerada automaticamente (Swagger UI) através do seu navegador em: 
👉 `http://localhost:8000/docs`

### Endpoints Disponíveis

#### `GET /`
Verifica o status da API.
- **Resposta de Exemplo:**
  ```json
  {
    "status": "API Online",
    "modelo": "LSTM - DIS"
  }
  ```

#### `GET /metrics`
Endpoint gerado automaticamente pelo Prometheus Instrumentator. Fornece métricas no formato do Prometheus sobre o tempo de resposta e consumo das requisições, ideal para monitoramento.

#### `POST /predict`
Recebe um array com 60 preços contínuos anteriores e retorna a predição para o preço do dia/minuto seguinte.
- **Corpo da Requisição (JSON):**
  A propriedade `prices` deve conter obrigatoriamente um array com **exatamente 60 valores**.
  ```json
  {
    "prices": [150.1, 151.2, 149.8, 152.0, ...] // Preencha com os 60 valores em ponto flutuante
  }
  ```
- **Resposta de Sucesso:**
  ```json
  {
    "predicted_next_price": 156.45231
  }
  ```
- **Erro (400 Bad Request):** Caso seja enviado um array com uma quantidade de elementos diferente de 60, ou que os valores não sejam compatíveis.
  ```json
  {
    "detail": "A API requer exatamente 60 preços históricos anteriores."
  }
  ```
