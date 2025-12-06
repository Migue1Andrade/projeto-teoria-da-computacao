import json
import random
import os

def generate_datasets():
    base_path = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(base_path, 'jsons')

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    scenarios = [
        {"name": "pequeno", "size": 1000, "type": "random"},
        {"name": "medio", "size": 10000, "type": "random"},
        {"name": "grande", "size": 100000, "type": "random"},
        {"name": "melhor_caso", "size": 50000, "type": "sorted"},
        {"name": "pior_caso", "size": 100000, "type": "reverse_sorted"}
    ]

    for scenario in scenarios:
        dataset_size = scenario["size"]
        dataset_type = scenario["type"]
        file_name = f"{scenario['name']}.json"

        print(f"Gerando dataset: {scenario['name']} ({dataset_size} itens)...")

        data_points = []
        if dataset_type == "random":
            data_points = [random.randint(0, dataset_size * 2) for _ in range(dataset_size)]
        elif dataset_type == "sorted":
            data_points = list(range(dataset_size))
        elif dataset_type == "reverse_sorted":
            data_points = list(range(dataset_size, 0, -1))

        output_path = os.path.join(output_dir, file_name)

        with open(output_path, 'w') as json_file:
            json.dump(data_points, json_file)

    print("Todos os datasets foram gerados na pasta src/data/jsons/")

if __name__ == "__main__":
    generate_datasets()
