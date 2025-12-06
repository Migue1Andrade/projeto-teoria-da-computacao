const fs = require('fs');
const { performance } = require('perf_hooks');
const { quickSort } = require('./quick-sort');
const path = require('path');

const NUM_RUNS = 20;

const TEST_FILES = [
    'dados-pequeno.json',
    'dados-medio.json',
    'dados-grande.json',
    'dados-melhor_caso.json',
    'dados-pior_caso.json'
];

const calculateStdDev = (times, average) => {
    const squaredDifferences = times.map(t => Math.pow(t - average, 2));
    const variance = squaredDifferences.reduce((a, b) => a + b, 0) / times.length;

    return Math.sqrt(variance);
};

const runExperiment = async () => {
    const generalResults = [];

    console.log(`\nStarting Quick Sort benchmark in Node.js (N=${NUM_RUNS} iterations per scenario).`);

    for (const fileName of TEST_FILES) {
        const filePath = path.join(__dirname, '../data/jsons', fileName);
        const rawData = fs.readFileSync(filePath);
        const datasetOriginal = JSON.parse(rawData);
        const arraySize = datasetOriginal.length;

        console.log(`\n--- Scenario: ${fileName} (Size: ${arraySize}) ---`);

        let times = [];

        for (let i = 0; i < NUM_RUNS; i++) {
            const input = JSON.parse(JSON.stringify(datasetOriginal));

            const start = performance.now();

            quickSort(input);

            const end = performance.now();

            times.push(end - start);
        }

        const average = times.reduce((a, b) => a + b, 0) / times.length;
        const standardDeviation = calculateStdDev(times, average);

        console.log(`Average: ${average.toFixed(4)} ms`);
        console.log(`Standard Deviation: ${standardDeviation.toFixed(4)} ms`);

        generalResults.push({
            scenario: fileName.replace('dados-', '').replace('.json', ''),
            size: arraySize,
            language: 'Node.js',
            average_ms: average,
            standard_deviation: standardDeviation,
            all_samples: times
        });
    }

    const resultsDir = path.join(__dirname, '../data/results');
    const resultsFilePath = path.join(resultsDir, 'quick-sort.json');
    const jsonOutput = JSON.stringify(generalResults, null, 2);

    if (!fs.existsSync(resultsDir)) {
        fs.mkdirSync(resultsDir, { recursive: true });
    }

    fs.writeFileSync(resultsFilePath, jsonOutput);

    console.log(`\n✅ OK: Complete results saved to ${resultsFilePath}`);
};

runExperiment();
