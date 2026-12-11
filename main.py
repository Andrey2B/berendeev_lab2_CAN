import json
import random
import time
from experiments.plotter import plot_results
from experiments.runner import run_all_experiments
import numpy as np


def print_summary_table(res):
    print("\n" + "=" * 80)
    print("ИТОГОВАЯ СВОДНАЯ ТАБЛИЦА ЭКСПЕРИМЕНТОВ")
    print("=" * 80)
    print(
        f"{'Эксперимент / Метрика':<32} | {'CAN (d=4)':<22} | {'Ping-Pong (BFS)':<22}"
    )
    print("-" * 80)

    for exp_key, exp_name in [
        ("Exp1_Stable", "1. Стабильная сеть"),
        ("Exp2_Churn", "2. Churn (7%)"),
        ("Exp3_MassiveFailure", "3. Масс. отказ (7%)"),
    ]:
        c = res[exp_key]["CAN"]
        p = res[exp_key]["PingPong"]

        h_c = f"{np.mean(c['hops']):.2f} ± {np.std(c['hops']):.2f}"
        h_p = f"{np.mean(p['hops']):.2f} ± {np.std(p['hops']):.2f}"
        l_c = f"{np.mean(c['latency']):.1f} ± {np.std(c['latency']):.1f} мс"
        l_p = f"{np.mean(p['latency']):.1f} ± {np.std(p['latency']):.1f} мс"
        m_c = f"{np.mean(c['messages']):.2f}"
        m_p = f"{np.mean(p['messages']):.2f}"
        s_c = f"{c['success_rate']:.1f}%"
        s_p = f"{p['success_rate']:.1f}%"

        print(f"[{exp_name}]")
        print(f"  - Число хопов (Hop Count)      | {h_c:<22} | {h_p:<22}")
        print(f"  - Задержка (Latency)          | {l_c:<22} | {l_p:<22}")
        print(f"  - Трафик (Messages/Lookup)    | {m_c:<22} | {m_p:<22}")
        print(f"  - Успешность (Success Rate)   | {s_c:<22} | {s_p:<22}")
        if exp_key != "Exp1_Stable":
            print(
                f"  - Оверхед поддержки           | {c['overhead']:<22.1f} | {p['overhead']:<22.1f}"
            )
            print(
                f"  - Время восстановления (T_rec)| {c['recovery_time']:<22.1f} | {p['recovery_time']:<22.1f}"
            )
        print("-" * 80)

    print(
        f"Размер таблицы (State Size)      | {res['Exp1_Stable']['CAN']['state_size']:.2f} записей          | {res['Exp1_Stable']['PingPong']['state_size']:.2f} записей"
    )
    print("=" * 80 + "\n")


def main():
    with open("configs/config.json", "r", encoding="utf-8") as f:
        cfg = json.load(f)

    random.seed(cfg.get("seed", 7))
    np.random.seed(cfg.get("seed", 7))

    t_start = time.time()
    results = run_all_experiments(cfg)
    print(f"-> Моделирование завершено за {time.time() - t_start:.2f} сек.")

    print_summary_table(results)
    plot_results(results, cfg)


if __name__ == "__main__":
    main()