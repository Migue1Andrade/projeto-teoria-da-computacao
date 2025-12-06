const fs = require('fs');
const path = require('path');

const DATA_SIZES = {
  pequeno: 1000,
  medio: 10000,
  grande: 100000,
  pior_caso: 50000,
  melhor_caso: 100000
};

const dataPath = path.join(__dirname, 'jsons');

if (!fs.existsSync(dataPath)) {
  fs.mkdirSync(dataPath, { recursive: true });
}

const generateRandomArray = size => Array.from({ length: size }, () => Math.floor(Math.random() * size));
const generateOrderedArray = size => Array.from({ length: size }, (_, i) => i);

fs.writeFileSync(path.join(dataPath, 'dados-pequeno.json'), JSON.stringify(generateRandomArray(DATA_SIZES.pequeno)));
fs.writeFileSync(path.join(dataPath, 'dados-medio.json'), JSON.stringify(generateRandomArray(DATA_SIZES.medio)));
fs.writeFileSync(path.join(dataPath, 'dados-grande.json'), JSON.stringify(generateRandomArray(DATA_SIZES.grande)));
fs.writeFileSync(path.join(dataPath, 'dados-melhor_caso.json'), JSON.stringify(generateRandomArray(DATA_SIZES.melhor_caso)));
fs.writeFileSync(path.join(dataPath, 'dados-pior_caso.json'), JSON.stringify(generateOrderedArray(DATA_SIZES.pior_caso)));

console.log('✅ Datasets gerados com sucesso na pasta "jsons"!');
