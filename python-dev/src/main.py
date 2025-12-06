import sys
import os
import json
from function.quick_sort import quick_sort
from function.benchmark import run_benchmark

def main():

    base_path = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_path, 'data', 'jsons')
    results_dir = os.path.join(base_path, 'data', 'results')

    if not os.path.exists(results_dir):
        os.makedirs(results_dir)

    scenarios_to_run = [
        {"file": "pequeno.json", "scenario_name": "pequeno", "expected_size": 1000},
        {"file": "medio.json", "scenario_name": "medio", "expected_size": 10000},
        {"file": "grande.json", "scenario_name": "grande", "expected_size": 100000},
        {"file": "melhor_caso.json", "scenario_name": "melhor_caso", "expected_size": 50000},
        {"file": "pior_caso.json", "scenario_name": "pior_caso", "expected_size": 100000},
    ]

    final_results = []

    print("Iniciando Benchmark em Python...\n")

    for scenario in scenarios_to_run:
        file_path = os.path.join(data_dir, scenario["file"])

        try:
            with open(file_path, 'r') as f:
                input_data = json.load(f)

            print(f"Executando cenário: {scenario['scenario_name']}...")

            metrics = run_benchmark(quick_sort, input_data)

            result_object = {
                "scenario": scenario["scenario_name"],
                "size": len(input_data),
                "language": "Python",
                "average_ms": metrics["average_ms"],
                "standard_deviation": metrics["standard_deviation"],
                "all_samples": metrics["all_samples"]
            }

            final_results.append(result_object)
            print(f"  -> Média: {metrics['average_ms']:.4f} ms\n")

        except FileNotFoundError:
            print(f"Erro: Arquivo {scenario['file']} não encontrado. Rode o generate_data.py primeiro.")

    output_file = os.path.join(results_dir, 'quick-sort.json')
    with open(output_file, 'w') as f:
        json.dump(final_results, f, indent=2)

    print(f"Benchmark finalizado! Resultados salvos em: {output_file}")

if __name__ == "__main__":
    main()
