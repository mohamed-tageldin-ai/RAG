# RAG

This project is a RAG for multi-generation model (Local, Gemini, OpenAi)

## Requirments

- python 3.14 or later

#### Install Dependencies

```bash
sudo apt update
sudo apt install build-essential libpq-dev
```

#### Install Python using "MiniConda"

1) Downlaod and install "MiniConda" from [here](www.anaconda.com/docs/getting-started/installation)
2) Create a new environment using following command:

```
conda create -n rag python=3.14
```

3) Activate the environment:

```bash
conda activate rag
```

#### (Optional) Setup your command line for better readability

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```
### (Optional) Run Free Ollama Local LLM Server using Colab + Ngrok

- Check the [notebook](https://colab.research.google.com/drive/1GQWHdb7ARFK57KJs9z5uajn943_03T9I)


## Installation

#### Install the required packages

```bash
pip install -r requirements.txt
```

#### Setup the environment variables

```bash
cp .env.examle .env
```

set your environment variables in the `.env` file. like `GEMINI_API_KEY` value.

## Run Docker Compose Services

```bash
cd docker
cp .env.example .env
```

- update `.env` with your credentials

```bash
cd docker
sudo docker compose up -d
```

## Run the FastAPI server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

## POSTMAN Collection

Download the POSTMAN collection from [/assets/rag.postman_collection.json](/rag.postman_collection.json)
