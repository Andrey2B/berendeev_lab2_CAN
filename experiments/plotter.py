import matplotlib.pyplot as plt
import numpy as np


def plot_results(res, cfg):
    out_file = cfg.get("output_plot", "can_var7_berendeev.png")
    fig, axes = plt.subplots(2, 3, figsize=(18, 11))
    fig.suptitle(
        f"Результаты ЛР2 (Вариант 7: {cfg['student']} | CAN d={cfg['dimension_d']} vs BFS Ping-Pong, N={cfg['num_nodes']}, Отказы={int(cfg['fail_rate']*100)}%)",
        fontsize=14,
        fontweight="bold",
    )

    # Hop Count
    ax1 = axes[0, 0]
    ax1.boxplot(
        [
            res["Exp1_Stable"]["CAN"]["hops"],
            res["Exp1_Stable"]["PingPong"]["hops"],
        ],
        tick_labels=["CAN (d=4)", "Ping-Pong (BFS)"],
        patch_artist=True,
        boxprops=dict(facecolor="#4C72B0"),
        medianprops=dict(color="yellow", linewidth=2),
    )
    ax1.set_title("1. Число хопов (Стабильная сеть)")
    ax1.set_ylabel("Количество хопов")
    ax1.grid(True, linestyle="--", alpha=0.5)

    # Lookup Latency
    ax2 = axes[0, 1]
    ax2.boxplot(
        [
            res["Exp1_Stable"]["CAN"]["latency"],
            res["Exp1_Stable"]["PingPong"]["latency"],
        ],
        tick_labels=["CAN (d=4)", "Ping-Pong (BFS)"],
        patch_artist=True,
        boxprops=dict(facecolor="#55A868"),
        medianprops=dict(color="black", linewidth=2),
    )
    ax2.set_title("2. Задержка поиска (мс) (Стабильная сеть)")
    ax2.set_ylabel("Задержка (мс)")
    ax2.grid(True, linestyle="--", alpha=0.5)

    # State Size
    ax3 = axes[0, 2]
    states = [
        res["Exp1_Stable"]["CAN"]["state_size"],
        res["Exp1_Stable"]["PingPong"]["state_size"],
    ]
    bars = ax3.bar(
        ["CAN (2·d соседей)", "Ping-Pong (Степень)"],
        states,
        color=["#2b5c8f", "#c44e52"],
        width=0.45,
    )
    ax3.set_title("3. Размер таблицы маршрутизации")
    ax3.set_ylabel("Ср. количество записей на узел")
    for b in bars:
        ax3.text(
            b.get_x() + b.get_width() / 2.0,
            b.get_height() + 0.15,
            f"{b.get_height():.2f}",
            ha="center",
            fontweight="bold",
        )
    ax3.set_ylim(0, 12)
    ax3.grid(True, linestyle="--", alpha=0.5)

    # Success Rate
    ax4 = axes[1, 0]
    scenarios = ["Стабильная", "Churn (7%)", "Масс. отказ (7%)"]
    can_sr = [
        res["Exp1_Stable"]["CAN"]["success_rate"],
        res["Exp2_Churn"]["CAN"]["success_rate"],
        res["Exp3_MassiveFailure"]["CAN"]["success_rate"],
    ]
    pp_sr = [
        res["Exp1_Stable"]["PingPong"]["success_rate"],
        res["Exp2_Churn"]["PingPong"]["success_rate"],
        res["Exp3_MassiveFailure"]["PingPong"]["success_rate"],
    ]

    x = np.arange(len(scenarios))
    w = 0.35
    ax4.bar(x - w / 2, can_sr, w, label="CAN (d=4)", color="#4C72B0")
    ax4.bar(x + w / 2, pp_sr, w, label="Ping-Pong (BFS)", color="#C44E52")
    ax4.set_xticks(x)
    ax4.set_xticklabels(scenarios)
    ax4.set_title("4. Доля успешных поисков (Success Rate, %)")
    ax4.set_ylabel("Успешность (%)")
    ax4.set_ylim(0, 115)
    ax4.legend(loc="lower left")
    ax4.grid(True, linestyle="--", alpha=0.5)

    # Messages per Lookup (Log-scale)
    ax5 = axes[1, 1]
    can_msg = [
        np.mean(res["Exp1_Stable"]["CAN"]["messages"]),
        np.mean(res["Exp2_Churn"]["CAN"]["messages"]),
        np.mean(res["Exp3_MassiveFailure"]["CAN"]["messages"]),
    ]
    pp_msg = [
        np.mean(res["Exp1_Stable"]["PingPong"]["messages"]),
        np.mean(res["Exp2_Churn"]["PingPong"]["messages"]),
        np.mean(res["Exp3_MassiveFailure"]["PingPong"]["messages"]),
    ]

    ax5.plot(
        scenarios,
        can_msg,
        marker="o",
        linewidth=2.5,
        label="CAN (d=4)",
        color="#4C72B0",
    )
    ax5.plot(
        scenarios,
        pp_msg,
        marker="s",
        linewidth=2.5,
        label="Ping-Pong (BFS)",
        color="#C44E52",
    )
    ax5.set_yscale("log")
    ax5.set_title("5. Сообщений на 1 поиск (Log-шкала)")
    ax5.set_ylabel("Число сообщений (log)")
    ax5.legend()
    ax5.grid(True, linestyle="--", alpha=0.5)

    # Maintenance Overhead
    ax6 = axes[1, 2]
    churn_oh = [
        res["Exp2_Churn"]["CAN"]["overhead"],
        res["Exp2_Churn"]["PingPong"]["overhead"],
    ]
    shock_oh = [
        res["Exp3_MassiveFailure"]["CAN"]["overhead"],
        res["Exp3_MassiveFailure"]["PingPong"]["overhead"],
    ]

    x2 = np.arange(2)
    ax6.bar(x2 - w / 2, churn_oh, w, label="Churn (7%)", color="#8172B2")
    ax6.bar(
        x2 + w / 2, shock_oh, w, label="Массовый сбой (7%)", color="#CCB974"
    )
    ax6.set_xticks(x2)
    ax6.set_xticklabels(["CAN (d=4)", "Ping-Pong (BFS)"])
    ax6.set_title("6. Служебный оверхед (сообщ/узел/шаг)")
    ax6.set_ylabel("Служебных сообщений")
    ax6.legend()
    ax6.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(out_file, dpi=300)
    print(f"-> Итоговые графики успешно сохранены в файл '{out_file}'")
    plt.show()