# 💻 Projeto Teoria da Computação: Quick Sort Benchmark

Este projeto contém implementações do algoritmo **Quick Sort** em **Node.js** e **Python**, focadas em realizar benchmarks de tempo de execução e análise de complexidade $O(n \log n)$ vs $O(n^2)$.

---

## 📂 Estrutura de Diretórios

O projeto está dividido em duas pastas principais, cada uma contendo a estrutura de dados, funções e o ponto de entrada da sua respectiva linguagem:

---

## Como rodar os algoritmos em Node.js

1. **Acesse a pasta do Node.js:**
   ```sh
   cd node-dev
   ```
2. **Instale as dependências:**
   ```sh
   npm install
   ```
3. **Gere os dados de teste (se necessário):**
   ```sh
   node src/data/generate-data.js
   ```
   Isso irá criar os arquivos JSON de dados em `src/data/jsons/`.
4. **Execute o benchmark:**
   ```sh
   node src/function/benchmark.js
   ```
   O resultado será salvo em `src/data/results/quick-sort.json`.
5. **Para rodar os algoritmos individualmente:**
   Edite e execute `index.js` conforme desejar:
   ```sh
   node index.js
   ```

---

## Como rodar os algoritmos em Python

1. **Acesse a pasta do Python:**
   ```sh
   cd python-dev/src
   ```
2. **(Opcional) Crie um ambiente virtual:**
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Gere os dados de teste (se necessário):**
   ```sh
   python data/generate_data.py
   ```
   Isso irá criar os arquivos JSON de dados em `data/jsons/`.
4. **Execute o benchmark:**
   ```sh
   python main.py
   ```
   O resultado será salvo em `data/results/quick-sort.json`.
