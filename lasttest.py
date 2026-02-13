import matplotlib.pyplot as plt
import numpy as np
import os

def plot_lasttest_chart(save_dir: str | None = None, show: bool = False):
    # -----------------------------
    # Realistische Testdaten
    # -----------------------------
    login_times = np.random.normal(loc=22, scale=3, size=60)
    latency = [6.5, 7.2, 7.8, 8.1, 8.4, 7.9, 7.3, 7.0, 6.8, 6.6]
    nas_read = [820, 900, 950, 980, 1000, 970, 940, 910, 880, 860]
    nas_write = [780, 850, 900, 940, 960, 930, 900, 870, 840, 820]
    vlan_loss = {
        "Students→Teachers": 0,
        "Students→Office": 0,
        "Students→Server": 0,
        "Students→Internet": 0.2
    }
    monitoring_temp = [42, 45, 48, 52, 55, 57, 56, 54, 50, 47]
    monitoring_io = [30, 40, 55, 70, 85, 90, 88, 75, 60, 45]
    restore_times = [18, 20, 19, 21, 22]

    # -----------------------------
    # Chart-Layout
    # -----------------------------
    fig, axs = plt.subplots(3, 2, figsize=(16, 12))
    fig.suptitle("Lasttest – Gesamtübersicht aller Testfälle", fontsize=18)

    axs[0, 0].boxplot(login_times)
    axs[0, 0].set_title("TC-L01: Loginzeiten (60 Clients)")
    axs[0, 0].set_ylabel("Sekunden")

    axs[0, 1].plot(latency, marker='o', color='darkblue')
    axs[0, 1].set_title("TC-L02: Latenzverlauf")
    axs[0, 1].set_ylabel("ms")
    axs[0, 1].set_xlabel("Messpunkt")

    axs[1, 0].plot(nas_read, label="Lesen (MB/s)", marker='o')
    axs[1, 0].plot(nas_write, label="Schreiben (MB/s)", marker='o')
    axs[1, 0].set_title("TC-L02/03: NAS Durchsatz")
    axs[1, 0].set_ylabel("MB/s")
    axs[1, 0].legend()

    axs[1, 1].bar(vlan_loss.keys(), vlan_loss.values(), color='orange')
    axs[1, 1].set_title("TC-L04: VLAN Paketverlust")
    axs[1, 1].set_ylabel("Paketverlust (%)")

    axs[2, 0].plot(monitoring_temp, label="Temperatur (°C)", color='red')
    axs[2, 0].plot(monitoring_io, label="I/O-Auslastung (%)", color='green')
    axs[2, 0].set_title("TC-L05: Monitoring Alerts")
    axs[2, 0].legend()

    axs[2, 1].bar(range(len(restore_times)), restore_times, color='purple')
    axs[2, 1].set_title("TC-L06: Snapshot Restore Zeiten")
    axs[2, 1].set_ylabel("Sekunden")

    plt.tight_layout()

    # -----------------------------
    # Speicherort definieren
    # -----------------------------
    if save_dir is None:
        # Standard: gleicher Ordner wie dieses Skript
        save_dir = os.path.dirname(os.path.abspath(__file__))
    save_path = os.path.join(save_dir, "lasttest_chart.png")

    # Ordner prüfen / erstellen
    if not os.path.exists(save_dir):
        print(f"Ordner existiert nicht – wird erstellt: {save_dir}")
        os.makedirs(save_dir, exist_ok=True)

    # -----------------------------
    # Grafik speichern
    # -----------------------------
    try:
        plt.savefig(save_path, dpi=300)
        print(f"Grafik erfolgreich gespeichert unter:\n{save_path}")
    except Exception as e:
        print("Fehler beim Speichern:", e)

    if show:
        plt.show()
    else:
        # Sicherstellen, dass Ressourcen freigegeben werden
        plt.close(fig)


if __name__ == "__main__":
    plot_lasttest_chart(show=False)
