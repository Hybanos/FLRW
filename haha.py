import matplotlib.pyplot as plt
from matplotlib.widgets import Button, Slider
import math

dt = 0.01

G = 6.674e-11
c = 299792458
# H_0 = 2.26e-18
H_0 = 0.07

class Universe:
    omega_m = 0.3
    omega_r = 0
    omega_L = 0.7
    # omega_k = 1 - (omega_m + omega_r + omega_L)
    omega_k = 0

    time_range = 20
u = Universe

tmp=[]
def integrate(time):
    a = 1
    t = 0
    sign = 1
    v1 = [a]
    t1 = [0]
    for i in range(int(u.time_range) * 100):
        density = u.omega_m*a**-1 + u.omega_r*a**-2 + u.omega_L*a**2 + u.omega_k

        if density < 0:
            sign = -1

        da_dt = sign * H_0 * math.sqrt(abs(density))
        a = a + da_dt * dt * time
        t += dt * time

        if a < 0:
            v1.append(0)
            t1.append(t)
            break
        v1.append(a)
        t1.append(t)

    return t1, v1

def interactive():
    fig, ax = plt.subplots()
    fig.subplots_adjust(bottom=0.3)
    line1, = ax.plot(*integrate(1), color="C0")
    line2, = ax.plot(*integrate(-1), color="C1")

    sliders = [Slider(
        ax=fig.add_axes([0.24, 0.15 - 0.03 * i, 0.65, 0.03]),
        label=l,
        valmin=mi,
        valmax=ma,
        valinit=init
    ) for i, l, mi, ma, init in zip(list(range(4)),
                            ["matter", "radiation", "dark energy", "time range"],
                            [0, 0, 0,  0],
                            [20, 2, 2, 1000],
                            [u.omega_m, u.omega_r, u.omega_L, u.time_range])]

    def update(val):
        u.omega_m = sliders[0].val
        u.omega_r = sliders[1].val
        u.omega_L = sliders[2].val
        u.omega_k = 1 - (u.omega_m + u.omega_r + u.omega_L)
        u.time_range = sliders[3].val

        line1.set_data(integrate(1))
        line2.set_data(integrate(-1))
        ax.relim()
        ax.autoscale_view()
        fig.canvas.draw()

    for s in sliders:
        s.on_changed(update)

    reset = fig.add_axes([0.0, 0.025, 0.1, 0.04])
    button = Button(reset, "Reset", hovercolor="0.975")
    def reset(event):
        for s in sliders:
            s.reset()
    button.on_clicked(reset)

    ax.set_title("Universe scale factor")
    ax.set_xlabel("time (Gyears)")
    ax.set_ylabel("universe relative size")
    ax.grid()
    # plt.savefig("haha.svg")
    plt.show()

def compact():
    u.time_range = 25

    plt.plot(*integrate(1), color="C0", label="$\\Omega_m=0.3 \\quad \\Omega_\\Lambda=0.7$")
    plt.plot(*integrate(-1), color="C0")
    u.omega_m = 0.3
    u.omega_L = 0.0
    u.omega_k = 1 - (u.omega_m + u.omega_r + u.omega_L)
    plt.plot(*integrate(1), color="C1", label="$\\Omega_m=0.3 \\quad \\Omega_\\Lambda=0$")
    plt.plot(*integrate(-1), color="C1")
    u.omega_m = 1
    u.omega_L = 0.0
    u.omega_k = 1 - (u.omega_m + u.omega_r + u.omega_L)
    plt.plot(*integrate(1), color="C2", label="$\\Omega_m=1 \\quad \\Omega_\\Lambda=0$")
    plt.plot(*integrate(-1), color="C2")
    u.omega_m = 5
    u.omega_L = 0.0
    u.omega_k = 1 - (u.omega_m + u.omega_r + u.omega_L)
    plt.plot(*integrate(1), color="C3", label="$\\Omega_m=5 \\quad \\Omega_\\Lambda=0$")
    plt.plot(*integrate(-1), color="C3")

    plt.legend()
    plt.title("FLRW scenario comparison")
    plt.xlabel("time (Gyears)")
    plt.ylabel("Universe scale factor")
    plt.grid()

    # plt.savefig("compact.svg")
    plt.show()

if __name__ == "__main__":
    # interactive()
    compact()