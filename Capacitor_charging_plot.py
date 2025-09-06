import numpy as np
import matplotlib.pyplot as plt


time=np.linspace(0, 10,100)


def capacitor_charge(t,V0,RC):
    return V0*(1-np.exp(-t/RC))

V0=int(input("Initial Voltage- "))
RC=int(input("RC constant- "))

voltage=capacitor_charge(time, V0, RC)

plt.plot(time,voltage,label="Capacitor charging curve",color="blue")
plt.title("Capacitor Charging Curve")
plt.grid(True)
plt.xlabel("Time")
plt.ylabel("Voltage(V)")
plt.xlim(0,10)
plt.ylim(0, 10.5)
plt.savefig("Capacitor_Charging_Curve.png", dpi=700)
plt.show()