import simpy
import random
import numpy as np
import matplotlib.pyplot as plt

# Configuración inicial
RANDOM_SEED = 42
random.seed(RANDOM_SEED)
MEMORY_CAPACITY = 100
CPU_SPEED = 3  # Instrucciones por unidad de tiempo
INTERVALS = [10, 5, 1]  # Intervalos de llegada de procesos
PROCESS_COUNTS = [25, 50, 100, 150, 200]  # Número de procesos a simular

# Clase para representar un proceso
class Process:
    instances = []  # Lista para almacenar todas las instancias de procesos

    def __init__(self, env, name, ram, cpu):
        self.env = env
        self.name = name
        self.ram = ram
        self.cpu = cpu
        self.instructions = random.randint(1, 10)  # Instrucciones totales
        self.memory_needed = random.randint(1, 10)  # Memoria requerida
        self.start_time = 0
        self.end_time = 0
        Process.instances.append(self)  # Registrar la instancia

    def run(self):
        self.start_time = self.env.now
        print(f"{self.name} llega al sistema en t={self.start_time}")

        # Estado New: Solicitar memoria RAM
        yield self.ram.get(self.memory_needed)
        print(f"{self.name} obtiene {self.memory_needed} unidades de RAM en t={self.env.now}")

        # Estado Ready: Esperar CPU
        with self.cpu.request() as req:
            yield req

            # Estado Running: Ejecutar instrucciones
            while self.instructions > 0:
                print(f"{self.name} está ejecutando en t={self.env.now}")
                yield self.env.timeout(1)  # 1 unidad de tiempo
                self.instructions -= min(CPU_SPEED, self.instructions)

                # Verificar si el proceso termina o va a Waiting
                if self.instructions <= 0:
                    break
                elif random.randint(1, 21) == 1:
                    print(f"{self.name} va a Waiting en t={self.env.now}")
                    yield self.env.timeout(random.randint(1, 5))  # Simular I/O
                    print(f"{self.name} regresa a Ready en t={self.env.now}")

        # Estado Terminated: Liberar recursos
        yield self.ram.put(self.memory_needed)
        self.end_time = self.env.now
        print(f"{self.name} termina en t={self.end_time}")

# Función para generar procesos
def process_generator(env, ram, cpu, interval):
    for i in range(NUM_PROCESSES):
        p = Process(env, f"Proceso {i}", ram, cpu)
        env.process(p.run())
        yield env.timeout(random.expovariate(1.0 / interval))

# Función para ejecutar la simulación
def run_simulation(memory_capacity, cpu_speed, num_processes, interval):
    env = simpy.Environment()
    ram = simpy.Container(env, init=memory_capacity, capacity=memory_capacity)
    cpu = simpy.Resource(env, capacity=1)

    # Reiniciar la lista de instancias de procesos
    Process.instances = []

    # Ejecutar la simulación
    env.process(process_generator(env, ram, cpu, interval))
    env.run()

    # Calcular métricas
    times = [p.end_time - p.start_time for p in Process.instances]
    avg_time = np.mean(times)
    std_time = np.std(times)
    return avg_time, std_time

# Función principal
def main():
    results = {}

    # Variar el número de procesos y los intervalos de llegada
    for interval in INTERVALS:
        results[interval] = {"process_counts": [], "avg_times": [], "std_times": []}
        for num_processes in PROCESS_COUNTS:
            global NUM_PROCESSES
            NUM_PROCESSES = num_processes
            avg_time, std_time = run_simulation(MEMORY_CAPACITY, CPU_SPEED, num_processes, interval)
            results[interval]["process_counts"].append(num_processes)
            results[interval]["avg_times"].append(avg_time)
            results[interval]["std_times"].append(std_time)
            print(f"Intervalo {interval}, Procesos {num_processes}: Tiempo promedio = {avg_time}, Desviación estándar = {std_time}")

    # Graficar resultados
    for interval in INTERVALS:
        plt.plot(results[interval]["process_counts"], results[interval]["avg_times"], marker='o', label=f"Intervalo {interval}")
    plt.xlabel("Número de procesos")
    plt.ylabel("Tiempo promedio en el sistema")
    plt.title("Tiempo promedio de ejecución de procesos")
    plt.legend()
    plt.show()

# Ejecutar el programa
if __name__ == "__main__":
    main()